from __future__ import annotations

import time
from concurrent.futures import ThreadPoolExecutor, as_completed
from typing import Literal, TypedDict
from uuid import uuid4

try:
    from langgraph.graph import END, START, StateGraph
except ImportError:  # pragma: no cover - lightweight fallback for offline execution
    START = "__start__"
    END = "__end__"

    class _CompiledGraph:
        def __init__(self, nodes, edges, conditional_edges):
            self.nodes = nodes
            self.edges = edges
            self.conditional_edges = conditional_edges

        def invoke(self, initial_state):
            state = dict(initial_state)
            current = self.edges[START]
            while current != END:
                update = self.nodes[current](state) or {}
                state.update(update)
                if current in self.conditional_edges:
                    condition_fn, mapping = self.conditional_edges[current]
                    current = mapping[condition_fn(state)]
                else:
                    current = self.edges[current]
            return state

    class StateGraph:
        def __init__(self, _state_type):
            self.nodes = {}
            self.edges = {}
            self.conditional_edges = {}

        def add_node(self, name, fn):
            self.nodes[name] = fn

        def add_edge(self, source, target):
            self.edges[source] = target

        def add_conditional_edges(self, source, condition_fn, mapping):
            self.conditional_edges[source] = (condition_fn, mapping)

        def compile(self):
            return _CompiledGraph(self.nodes, self.edges, self.conditional_edges)
 
from agent_marketplace.audit import AuditStore
from agent_marketplace.directory import ProviderDirectory
from agent_marketplace.memory import LocalVectorMemory
from agent_marketplace.observability import MetricsStore
from agent_marketplace.schemas import (
    BookingRequest,
    BookingResult,
    CustomerRequest,
    EscalationRequest,
    EscalationResult,
    HandoffEnvelope,
    HandoffType,
    JobCategory,
    MarketplaceResponse,
    MemoryHit,
    Protocol,
    ProviderAttempt,
    RankedProvider,
    RouteDecision,
)
from agent_marketplace.services import HumanDispatcher, ProviderRuntime
from agent_marketplace.translation import (
    localize_escalation,
    localize_success,
    localize_unsupported,
    normalize_problem_text,
)


class MarketState(TypedDict, total=False):
    trace_id: str
    request: CustomerRequest
    normalized_text: str
    route: dict
    provider_ids: list[str]
    ranked_providers: list[dict]
    provider_attempts: list[dict]
    booking_result: dict | None
    escalation_result: dict | None
    unsupported: bool
    attempts: list[str]
    memory_hits: list[dict]
    response: dict
    started_at: float


class MarketplaceGraph:
    def __init__(
        self,
        directory: ProviderDirectory,
        provider_runtime: ProviderRuntime,
        human_dispatcher: HumanDispatcher,
        audit: AuditStore,
        memory: LocalVectorMemory,
        metrics: MetricsStore,
    ) -> None:
        self.directory = directory
        self.provider_runtime = provider_runtime
        self.human_dispatcher = human_dispatcher
        self.audit = audit
        self.memory = memory
        self.metrics = metrics
        self.graph = self._build()

    def _classify(self, text: str) -> RouteDecision:
        plumbing_terms = ["leak", "pipe", "sink", "faucet", "drain", "toilet", "water heater", "clog"]
        electrical_terms = ["electrical", "power", "outlet", "wire", "breaker", "light"]
        hvac_terms = ["ac", "air conditioner", "heater", "furnace", "hvac"]
        plumbing_hits = sum(term in text for term in plumbing_terms)
        electrical_hits = sum(term in text for term in electrical_terms)
        hvac_hits = sum(term in text for term in hvac_terms)
        if plumbing_hits >= max(electrical_hits, hvac_hits) and plumbing_hits > 0:
            return RouteDecision(category=JobCategory.PLUMBING, confidence=min(0.65 + plumbing_hits * 0.1, 0.98), reason="Detected plumbing keywords.", extracted_problem=text)
        if electrical_hits > max(plumbing_hits, hvac_hits):
            return RouteDecision(category=JobCategory.ELECTRICAL, confidence=min(0.65 + electrical_hits * 0.1, 0.98), reason="Detected electrical keywords.", extracted_problem=text)
        if hvac_hits > max(plumbing_hits, electrical_hits):
            return RouteDecision(category=JobCategory.HVAC, confidence=min(0.65 + hvac_hits * 0.1, 0.98), reason="Detected HVAC keywords.", extracted_problem=text)
        return RouteDecision(category=JobCategory.UNKNOWN, confidence=0.3, reason="Not enough domain-specific evidence.", extracted_problem=text)

    def _build(self):
        workflow = StateGraph(MarketState)

        def intake(state: MarketState) -> MarketState:
            request = state["request"]
            normalized = normalize_problem_text(request.problem_text, request.language)
            return {
                "normalized_text": normalized,
                "trace_id": state.get("trace_id", str(uuid4())),
                "attempts": [],
                "provider_attempts": [],
                "memory_hits": [],
                "started_at": time.perf_counter(),
            }

        def route(state: MarketState) -> MarketState:
            decision = self._classify(state["normalized_text"])
            unsupported = decision.category != JobCategory.PLUMBING or decision.confidence < 0.6
            self.audit.append(
                state["trace_id"],
                {
                    "direction": "route",
                    "category": decision.category.value,
                    "confidence": decision.confidence,
                    "reason": decision.reason,
                },
            )
            return {"route": decision.model_dump(), "unsupported": unsupported}

        def route_condition(state: MarketState) -> Literal["unsupported", "provider_search"]:
            return "unsupported" if state["unsupported"] else "provider_search"

        def memory_lookup(state: MarketState) -> list[dict]:
            route = state.get("route", {})
            hits = self.memory.search(
                query_text=f"{state['normalized_text']} zipcode {state['request'].zipcode}",
                zipcode=state["request"].zipcode,
                category=route.get("category") if route.get("category") in {"plumbing", "electrical", "hvac", "unknown"} else None,
                limit=3,
            )
            self.metrics.record_memory_read(len(hits))
            self.audit.append(
                state["trace_id"],
                {"direction": "memory_lookup", "engine": self.memory.engine_name, "hit_count": len(hits), "hits": hits},
            )
            return hits

        def provider_search(state: MarketState) -> MarketState:
            request = state["request"]
            booking = BookingRequest(
                customer_name=request.customer_name,
                problem_summary=state["route"]["extracted_problem"],
                zipcode=request.zipcode,
                preferred_day=request.preferred_day,
                preferred_time=request.preferred_time,
                urgency=request.urgency,
            )
            hits = memory_lookup(state)
            ranked = self.directory.score_plumbing_candidates(booking)
            bonus_by_provider: dict[str, float] = {}
            for hit in hits:
                provider_id = hit.get("provider_id")
                if not provider_id or hit.get("status") != "booked":
                    continue
                bonus_by_provider[provider_id] = bonus_by_provider.get(provider_id, 0.0) + round(8.0 * float(hit.get("score", 0.0)), 2)
            for item in ranked:
                bonus = bonus_by_provider.get(item["provider_id"], 0.0)
                if bonus > 0:
                    item["score"] = round(item["score"] + bonus, 2)
                    item["match_reasons"].append(f"memory bonus +{bonus:.2f}")
            ranked.sort(key=lambda item: (-item["score"], item["priority"], item["response_minutes"], item["provider_name"]))
            for idx, item in enumerate(ranked, start=1):
                item["rank"] = idx
            self.audit.append(
                state["trace_id"],
                {
                    "direction": "ranking",
                    "strategy": "parallel_fanout_with_scoring_and_memory",
                    "candidate_count": len(ranked),
                    "ranked_candidates": ranked,
                },
            )
            return {"provider_ids": [item["provider_id"] for item in ranked], "ranked_providers": ranked, "memory_hits": hits}

        def _attempt_provider(trace_id: str, request: CustomerRequest, route: dict, candidate: dict) -> dict:
            provider_id = candidate["provider_id"]
            provider = self.directory.get(provider_id)
            envelope = HandoffEnvelope(
                protocol=provider.protocol,
                trace_id=trace_id,
                from_agent="coordinator",
                to_agent=provider_id,
                handoff_type=HandoffType.BOOK_JOB_REQUEST,
                payload=BookingRequest(
                    customer_name=request.customer_name,
                    problem_summary=route["extracted_problem"],
                    zipcode=request.zipcode,
                    preferred_day=request.preferred_day,
                    preferred_time=request.preferred_time,
                    urgency=request.urgency,
                ).model_dump(),
            )
            if provider.protocol == Protocol.API:
                response = self.provider_runtime.api_handoff(provider_id, envelope, hold_only=True)
            else:
                raw = self.provider_runtime.mcp_request(
                    provider_id,
                    {
                        "jsonrpc": "2.0",
                        "id": trace_id,
                        "method": "tools/call",
                        "params": {"name": "book_job", "arguments": {"envelope": envelope.model_dump()}},
                    },
                    hold_only=True,
                )
                response = HandoffEnvelope.model_validate(raw["result"]["envelope"])
            booking_result = BookingResult.model_validate(response.payload)
            return {
                "provider_id": booking_result.provider_id,
                "provider_name": booking_result.provider_name,
                "protocol": candidate["protocol"],
                "score": candidate["score"],
                "rank": candidate["rank"],
                "status": booking_result.status,
                "scheduled_for": booking_result.scheduled_for,
                "reason": booking_result.reason,
            }

        def try_booking(state: MarketState) -> MarketState:
            ranked = list(state.get("ranked_providers", []))
            if not ranked:
                return {"booking_result": None, "attempts": [], "provider_attempts": []}
            attempts = [candidate["provider_id"] for candidate in ranked]
            request = state["request"]
            futures = []
            results: list[dict] = []
            with ThreadPoolExecutor(max_workers=min(10, len(ranked))) as executor:
                for candidate in ranked:
                    futures.append(executor.submit(_attempt_provider, state["trace_id"], request, state["route"], candidate))
                for future in as_completed(futures):
                    results.append(future.result())
            results.sort(key=lambda item: item["rank"])
            self.metrics.record_provider_attempts(len(results))
            self.audit.append(
                state["trace_id"],
                {
                    "direction": "parallel_dispatch",
                    "provider_count": len(ranked),
                    "results": results,
                },
            )
            booked_results = [item for item in results if item["status"] == "booked"]
            if booked_results:
                best = min(booked_results, key=lambda item: item["rank"])
                self.provider_runtime.finalize_trace_booking(
                    state["trace_id"],
                    best["provider_id"],
                    best["scheduled_for"],
                    request.customer_name,
                    state["route"]["extracted_problem"],
                )
                booking = BookingResult(
                    status="booked",
                    provider_id=best["provider_id"],
                    provider_name=best["provider_name"],
                    scheduled_for=best["scheduled_for"],
                    reason="Booking confirmed.",
                )
                return {"booking_result": booking.model_dump(), "attempts": attempts, "provider_attempts": results}
            self.provider_runtime.finalize_trace_booking(
                state["trace_id"],
                None,
                None,
                request.customer_name,
                state["route"]["extracted_problem"],
            )
            return {"booking_result": None, "attempts": attempts, "provider_attempts": results}

        def booking_condition(state: MarketState) -> Literal["booked", "escalate"]:
            return "booked" if state.get("booking_result") else "escalate"

        def escalate(state: MarketState) -> MarketState:
            route = state["route"]
            reason = "Unsupported category for plumbing marketplace." if state.get("unsupported") else "All matching plumbing businesses reported no availability."
            envelope = HandoffEnvelope(
                protocol=Protocol.API,
                trace_id=state["trace_id"],
                from_agent="coordinator",
                to_agent="human_dispatcher",
                handoff_type=HandoffType.ESCALATION_REQUEST,
                payload=EscalationRequest(
                    reason=reason,
                    original_problem=state["request"].problem_text,
                    category=route["category"],
                    attempted_providers=state.get("attempts", []),
                ).model_dump(),
            )
            response = self.human_dispatcher.escalate(envelope)
            result = EscalationResult.model_validate(response.payload)
            return {"escalation_result": result.model_dump()}

        def _persist_memory(state: MarketState, status: str, provider_id: str | None, summary: str) -> None:
            request = state["request"]
            self.memory.add_case_memory(
                request_text=request.problem_text,
                normalized_text=state["normalized_text"],
                customer_name=request.customer_name,
                zipcode=request.zipcode,
                category=state["route"]["category"],
                status=status,
                provider_id=provider_id,
                summary=summary,
                metadata={"trace_id": state["trace_id"], "language": request.language},
            )
            self.metrics.record_memory_write()

        def finalize_booked(state: MarketState) -> MarketState:
            request = state["request"]
            booking = BookingResult.model_validate(state["booking_result"])
            summary = f"Booked {booking.provider_name} for a {state['route']['category']} issue in ZIP {request.zipcode} at {booking.scheduled_for or 'soon'}."
            _persist_memory(state, "booked", booking.provider_id, summary)
            latency_ms = (time.perf_counter() - state["started_at"]) * 1000
            self.metrics.record_request(status="booked", category=state["route"]["category"], latency_ms=latency_ms, provider=booking.provider_id)
            response = MarketplaceResponse(
                trace_id=state["trace_id"],
                status="booked",
                category=state["route"]["category"],
                provider=booking.provider_name,
                scheduled_for=booking.scheduled_for,
                localized_message=localize_success(request.language, booking.provider_name, booking.scheduled_for or "soon"),
                ranked_providers=[RankedProvider.model_validate(item) for item in state.get("ranked_providers", [])],
                provider_attempts=[ProviderAttempt.model_validate(item) for item in state.get("provider_attempts", [])],
                memory_hits=[MemoryHit.model_validate(item) for item in state.get("memory_hits", [])],
                audit_events=self.audit.list(state["trace_id"]),
            )
            return {"response": response.model_dump()}

        def finalize_escalated(state: MarketState) -> MarketState:
            request = state["request"]
            escalation = EscalationResult.model_validate(state["escalation_result"])
            if state.get("unsupported"):
                message = localize_unsupported(request.language, JobCategory(state["route"]["category"]), escalation.ticket_id)
                summary = f"Escalated unsupported {state['route']['category']} request in ZIP {request.zipcode}; sent to human dispatcher."
            else:
                message = localize_escalation(request.language, escalation.ticket_id)
                summary = f"Escalated plumbing request in ZIP {request.zipcode} after no provider had availability."
            _persist_memory(state, "escalated", None, summary)
            latency_ms = (time.perf_counter() - state["started_at"]) * 1000
            self.metrics.record_request(status="escalated", category=state["route"]["category"], latency_ms=latency_ms, escalated=True)
            response = MarketplaceResponse(
                trace_id=state["trace_id"],
                status="escalated",
                category=state["route"]["category"],
                human_ticket_id=escalation.ticket_id,
                localized_message=message,
                ranked_providers=[RankedProvider.model_validate(item) for item in state.get("ranked_providers", [])],
                provider_attempts=[ProviderAttempt.model_validate(item) for item in state.get("provider_attempts", [])],
                memory_hits=[MemoryHit.model_validate(item) for item in state.get("memory_hits", [])],
                audit_events=self.audit.list(state["trace_id"]),
            )
            return {"response": response.model_dump()}

        workflow.add_node("intake", intake)
        workflow.add_node("route_node", route)
        workflow.add_node("provider_search_node", provider_search)
        workflow.add_node("try_booking_node", try_booking)
        workflow.add_node("escalate_node", escalate)
        workflow.add_node("finalize_booked_node", finalize_booked)
        workflow.add_node("finalize_escalated_node", finalize_escalated)

        workflow.add_edge(START, "intake")
        workflow.add_edge("intake", "route_node")
        workflow.add_conditional_edges("route_node", route_condition, {"unsupported": "escalate_node", "provider_search": "provider_search_node"})
        workflow.add_edge("provider_search_node", "try_booking_node")
        workflow.add_conditional_edges("try_booking_node", booking_condition, {"booked": "finalize_booked_node", "escalate": "escalate_node"})
        workflow.add_edge("escalate_node", "finalize_escalated_node")
        workflow.add_edge("finalize_booked_node", END)
        workflow.add_edge("finalize_escalated_node", END)

        return workflow.compile()

    def invoke(self, request: CustomerRequest) -> MarketplaceResponse:
        initial_state: MarketState = {"request": request, "trace_id": str(uuid4())}
        result = self.graph.invoke(initial_state)
        return MarketplaceResponse.model_validate(result["response"])
