from __future__ import annotations

import threading
import time
from uuid import uuid4

from agent_marketplace.audit import AuditStore
from agent_marketplace.directory import ProviderDirectory, ProviderProfile
from agent_marketplace.observability import MetricsStore
from agent_marketplace.schemas import (
    BookingRequest,
    BookingResult,
    EscalationRequest,
    EscalationResult,
    HandoffEnvelope,
    HandoffType,
    Protocol,
)


def _candidate_slots(provider: ProviderProfile, booking: BookingRequest) -> list[str]:
    if booking.urgency == "emergency" and provider.supports_emergency:
        return [f"today {slot}" for slot in provider.schedule_by_day.get("today", [])]
    if booking.preferred_day:
        day = booking.preferred_day.lower()
        slots = provider.schedule_by_day.get(day, [])
        if booking.preferred_time:
            return [f"{day} {booking.preferred_time}"] if booking.preferred_time in slots else []
        return [f"{day} {slot}" for slot in slots]
    ordered: list[str] = []
    for day, slots in provider.schedule_by_day.items():
        if day == "today":
            continue
        ordered.extend(f"{day} {slot}" for slot in slots)
    return ordered


class BookingLedger:
    def __init__(self) -> None:
        self._lock = threading.Lock()
        self._confirmed: dict[tuple[str, str], dict] = {}
        self._holds: dict[tuple[str, str], str] = {}

    def hold_first_available(self, provider: ProviderProfile, booking: BookingRequest, trace_id: str) -> str | None:
        with self._lock:
            for slot in _candidate_slots(provider, booking):
                key = (provider.provider_id, slot)
                if key in self._confirmed:
                    continue
                existing_hold = self._holds.get(key)
                if existing_hold and existing_hold != trace_id:
                    continue
                self._holds[key] = trace_id
                return slot
        return None

    def confirm_hold(self, provider_id: str, slot: str, trace_id: str, customer_name: str, problem_summary: str) -> bool:
        key = (provider_id, slot)
        with self._lock:
            if self._holds.get(key) != trace_id:
                return False
            self._confirmed[key] = {
                "trace_id": trace_id,
                "customer_name": customer_name,
                "problem_summary": problem_summary,
            }
            del self._holds[key]
            return True

    def release_trace_holds(self, trace_id: str, except_key: tuple[str, str] | None = None) -> None:
        with self._lock:
            to_remove = [key for key, hold_trace_id in self._holds.items() if hold_trace_id == trace_id and key != except_key]
            for key in to_remove:
                del self._holds[key]

    def list_confirmed(self) -> list[dict]:
        with self._lock:
            return [
                {
                    "provider_id": provider_id,
                    "slot": slot,
                    **payload,
                }
                for (provider_id, slot), payload in sorted(self._confirmed.items())
            ]


class ProviderRuntime:
    def __init__(self, directory: ProviderDirectory, audit: AuditStore, metrics: MetricsStore, ledger: BookingLedger | None = None) -> None:
        self.directory = directory
        self.audit = audit
        self.metrics = metrics
        self.ledger = ledger or BookingLedger()

    def _simulate_provider_latency(self, provider: ProviderProfile) -> None:
        time.sleep(min(provider.response_minutes / 10000.0, 0.015))

    def _build_result(self, provider: ProviderProfile, booking: BookingRequest, trace_id: str, *, hold_only: bool, via: str) -> BookingResult:
        slot = self.ledger.hold_first_available(provider, booking, trace_id)
        if slot is None:
            return BookingResult(
                status="no_availability",
                provider_id=provider.provider_id,
                provider_name=provider.name,
                scheduled_for=None,
                reason="No matching availability for the requested service window.",
            )
        if hold_only:
            return BookingResult(
                status="booked",
                provider_id=provider.provider_id,
                provider_name=provider.name,
                scheduled_for=slot,
                reason="Tentative slot held for final coordinator confirmation.",
            )
        self.ledger.confirm_hold(provider.provider_id, slot, trace_id, booking.customer_name, booking.problem_summary)
        return BookingResult(
            status="booked",
            provider_id=provider.provider_id,
            provider_name=provider.name,
            scheduled_for=slot,
            reason=f"Booking confirmed{' through MCP tool call' if via == 'mcp' else ''}.",
        )

    def finalize_trace_booking(self, trace_id: str, provider_id: str | None, slot: str | None, customer_name: str, problem_summary: str) -> None:
        keep_key = None
        if provider_id and slot:
            self.ledger.confirm_hold(provider_id, slot, trace_id, customer_name, problem_summary)
            keep_key = (provider_id, slot)
        self.ledger.release_trace_holds(trace_id, except_key=keep_key)

    def api_handoff(self, provider_id: str, envelope: HandoffEnvelope, *, hold_only: bool = False) -> HandoffEnvelope:
        provider = self.directory.get(provider_id)
        booking = BookingRequest.model_validate(envelope.payload)
        self.metrics.record_protocol("api")
        self._simulate_provider_latency(provider)
        result = self._build_result(provider, booking, envelope.trace_id, hold_only=hold_only, via="api")
        response = HandoffEnvelope(
            protocol=Protocol.API,
            trace_id=envelope.trace_id,
            from_agent=provider.provider_id,
            to_agent=envelope.from_agent,
            handoff_type=HandoffType.BOOK_JOB_RESULT,
            payload=result.model_dump(),
        )
        self.audit.append(
            envelope.trace_id,
            {
                "direction": "request",
                "protocol": "api",
                "latency_hint_ms": provider.response_minutes * 10,
                "envelope": envelope.model_dump(),
            },
        )
        self.audit.append(
            envelope.trace_id,
            {
                "direction": "response",
                "protocol": "api",
                "latency_hint_ms": provider.response_minutes * 10,
                "envelope": response.model_dump(),
            },
        )
        return response

    def mcp_request(self, provider_id: str, request: dict, *, hold_only: bool = False) -> dict:
        provider = self.directory.get(provider_id)
        method = request.get("method")
        if method == "tools/list":
            return {
                "jsonrpc": "2.0",
                "id": request.get("id"),
                "result": {
                    "tools": [
                        {
                            "name": "book_job",
                            "description": "Book a plumbing job from a structured handoff envelope.",
                            "inputSchema": {
                                "type": "object",
                                "properties": {"envelope": {"type": "object"}},
                                "required": ["envelope"],
                            },
                        }
                    ]
                },
            }
        if method == "tools/call":
            args = request.get("params", {}).get("arguments", {})
            envelope = HandoffEnvelope.model_validate(args.get("envelope", {}))
            booking = BookingRequest.model_validate(envelope.payload)
            self.metrics.record_protocol("mcp")
            self._simulate_provider_latency(provider)
            result = self._build_result(provider, booking, envelope.trace_id, hold_only=hold_only, via="mcp")
            response_envelope = HandoffEnvelope(
                protocol=Protocol.MCP,
                trace_id=envelope.trace_id,
                from_agent=provider.provider_id,
                to_agent=envelope.from_agent,
                handoff_type=HandoffType.BOOK_JOB_RESULT,
                payload=result.model_dump(),
            )
            self.audit.append(
                envelope.trace_id,
                {
                    "direction": "request",
                    "envelope": envelope.model_dump(),
                    "protocol": "mcp",
                    "latency_hint_ms": provider.response_minutes * 10,
                },
            )
            self.audit.append(
                envelope.trace_id,
                {
                    "direction": "response",
                    "envelope": response_envelope.model_dump(),
                    "protocol": "mcp",
                    "latency_hint_ms": provider.response_minutes * 10,
                },
            )
            return {"jsonrpc": "2.0", "id": request.get("id"), "result": {"envelope": response_envelope.model_dump()}}
        return {"jsonrpc": "2.0", "id": request.get("id"), "error": {"code": -32601, "message": "Method not found"}}


class HumanDispatcher:
    def __init__(self, audit: AuditStore, metrics: MetricsStore) -> None:
        self.audit = audit
        self.metrics = metrics

    def escalate(self, envelope: HandoffEnvelope) -> HandoffEnvelope:
        request = EscalationRequest.model_validate(envelope.payload)
        self.metrics.record_protocol("api")
        ticket_id = f"HUM-{str(uuid4())[:8].upper()}"
        result = EscalationResult(
            status="human_notified",
            ticket_id=ticket_id,
            message=f"Human dispatcher notified because: {request.reason}",
            eta_minutes=15,
        )
        response = HandoffEnvelope(
            protocol=Protocol.API,
            trace_id=envelope.trace_id,
            from_agent="human_dispatcher",
            to_agent=envelope.from_agent,
            handoff_type=HandoffType.ESCALATION_RESULT,
            payload=result.model_dump(),
        )
        self.audit.append(envelope.trace_id, {"direction": "request", "protocol": "api", "envelope": envelope.model_dump()})
        self.audit.append(envelope.trace_id, {"direction": "response", "protocol": "api", "envelope": response.model_dump()})
        return response
