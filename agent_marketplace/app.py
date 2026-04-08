from __future__ import annotations

import os
import time

from fastapi import FastAPI, HTTPException, Request
from fastapi.responses import JSONResponse, PlainTextResponse
from pydantic import BaseModel

from agent_marketplace.audit import AuditStore
from agent_marketplace.directory import ProviderDirectory
from agent_marketplace.graph import MarketplaceGraph
from agent_marketplace.memory import create_memory_backend
from agent_marketplace.observability import MetricsStore
from agent_marketplace.schemas import CustomerRequest, HandoffEnvelope, MarketplaceResponse
from agent_marketplace.security import RateLimiter, enforce_api_key, get_request_identity, validate_handoff_target
from agent_marketplace.services import BookingLedger, HumanDispatcher, ProviderRuntime


class JsonRpcRequest(BaseModel):
    jsonrpc: str = "2.0"
    id: str | int | None = None
    method: str
    params: dict = {}


DEMO_SCENARIOS = {
    "happy_path": {
        "customer_name": "Ava",
        "language": "en",
        "problem_text": "There is a leak under my kitchen sink.",
        "zipcode": "14214",
        "preferred_day": "monday",
        "preferred_time": "09:00",
        "urgency": "normal",
    },
    "wrong_category": {
        "customer_name": "Ben",
        "language": "en",
        "problem_text": "My breaker keeps tripping and the hallway outlet is dead.",
        "zipcode": "14214",
        "urgency": "normal",
    },
    "no_availability": {
        "customer_name": "Cara",
        "language": "en",
        "problem_text": "My toilet is clogged and overflowing.",
        "zipcode": "14214",
        "preferred_day": "friday",
        "preferred_time": "20:00",
        "urgency": "normal",
    },
    "human_escalation": {
        "customer_name": "Dev",
        "language": "en",
        "problem_text": "Something is wrong at home and I need help.",
        "zipcode": "14214",
        "urgency": "normal",
    },
    "bonus_emergency_mcp_es": {
        "customer_name": "Elena",
        "language": "es",
        "problem_text": "Tengo una fuga en la tuberia del baño y necesito ayuda urgente.",
        "zipcode": "60601",
        "urgency": "emergency",
    },
}


def create_app() -> FastAPI:
    app = FastAPI(title="Agent Marketplace", version="2.3.0")

    audit = AuditStore()
    metrics = MetricsStore()
    memory = create_memory_backend()
    rate_limiter = RateLimiter(
        limit=int(os.getenv("MARKETPLACE_RATE_LIMIT", "120")),
        window_seconds=int(os.getenv("MARKETPLACE_RATE_WINDOW_SECONDS", "60")),
    )
    directory = ProviderDirectory()
    booking_ledger = BookingLedger()
    provider_runtime = ProviderRuntime(directory, audit, metrics, booking_ledger)
    human_dispatcher = HumanDispatcher(audit, metrics)
    graph = MarketplaceGraph(directory, provider_runtime, human_dispatcher, audit, memory, metrics)

    app.state.audit = audit
    app.state.metrics = metrics
    app.state.memory = memory
    app.state.rate_limiter = rate_limiter
    app.state.directory = directory
    app.state.provider_runtime = provider_runtime
    app.state.booking_ledger = booking_ledger
    app.state.human_dispatcher = human_dispatcher
    app.state.graph = graph

    @app.middleware("http")
    async def security_and_timing(request: Request, call_next):
        protected = request.method == "POST" and (
            request.url.path.startswith("/marketplace/")
            or request.url.path.startswith("/providers/")
        )
        if protected:
            identity = get_request_identity(request)
            allowed, retry_after = app.state.rate_limiter.check(identity)
            if not allowed:
                app.state.metrics.record_rate_limit_rejection()
                return JSONResponse(status_code=429, content={"detail": "Rate limit exceeded"}, headers={"Retry-After": str(retry_after)})
            try:
                enforce_api_key(request)
            except HTTPException as exc:
                app.state.metrics.record_auth_failure()
                return JSONResponse(status_code=exc.status_code, content={"detail": exc.detail})
        started = time.perf_counter()
        response = await call_next(request)
        response.headers["X-Process-Time-Ms"] = str(round((time.perf_counter() - started) * 1000, 2))
        return response

    @app.get("/health")
    def health() -> dict:
        return {
            "ok": True,
            "framework": "langgraph",
            "protocols": ["api", "mcp"],
            "ui": ["streamlit"],
            "provider_count": len(app.state.directory.providers),
            "routing": "parallel_scored_fanout",
            "memory_backend": app.state.memory.engine_name,
            "security": {
                "api_key_enabled": bool(os.getenv("MARKETPLACE_API_KEY", "").strip()),
                "rate_limit": app.state.rate_limiter.limit,
            },
        }

    @app.get("/providers")
    def providers() -> dict:
        return {
            "providers": [
                {
                    "provider_id": provider.provider_id,
                    "name": provider.name,
                    "protocol": provider.protocol.value,
                    "zipcodes": provider.zipcodes,
                    "supports_emergency": provider.supports_emergency,
                    "priority": provider.priority,
                    "rating": provider.rating,
                    "response_minutes": provider.response_minutes,
                    "service_radius_note": provider.service_radius_note,
                    "schedule_by_day": provider.schedule_by_day,
                }
                for provider in sorted(app.state.directory.providers.values(), key=lambda item: (item.priority, item.response_minutes, item.name))
            ]
        }

    @app.get("/demo/scenarios")
    def demo_scenarios() -> dict:
        return {"scenarios": DEMO_SCENARIOS}

    @app.post("/marketplace/submit", response_model=MarketplaceResponse)
    def submit(request: CustomerRequest) -> MarketplaceResponse:
        return app.state.graph.invoke(request)

    @app.post("/providers/{provider_id}/handoff", response_model=HandoffEnvelope)
    def provider_handoff(provider_id: str, envelope: HandoffEnvelope) -> HandoffEnvelope:
        if provider_id not in app.state.directory.providers:
            raise HTTPException(status_code=404, detail="Unknown provider")
        validate_handoff_target(provider_id, envelope.to_agent, "api", envelope.protocol.value)
        return app.state.provider_runtime.api_handoff(provider_id, envelope)

    @app.post("/providers/{provider_id}/mcp")
    def provider_mcp(provider_id: str, request: JsonRpcRequest) -> dict:
        if provider_id not in app.state.directory.providers:
            raise HTTPException(status_code=404, detail="Unknown provider")
        if request.method == "tools/call":
            args = request.params.get("arguments", {})
            envelope = HandoffEnvelope.model_validate(args.get("envelope", {}))
            validate_handoff_target(provider_id, envelope.to_agent, "mcp", envelope.protocol.value)
        return app.state.provider_runtime.mcp_request(provider_id, request.model_dump())

    @app.get("/traces/{trace_id}")
    def trace(trace_id: str) -> dict:
        return {"trace_id": trace_id, "events": app.state.audit.list(trace_id)}

    @app.get("/memory/stats")
    def memory_stats() -> dict:
        return app.state.memory.stats()

    @app.get("/memory/search")
    def memory_search(q: str, zipcode: str | None = None, category: str | None = None, limit: int = 5) -> dict:
        return {"hits": app.state.memory.search(query_text=q, zipcode=zipcode, category=category, limit=limit)}


    @app.get("/memory/records")
    def memory_records(limit: int = 20) -> dict:
        return {"records": app.state.memory.recent(limit=limit)}

    @app.get("/bookings")
    def bookings() -> dict:
        return {"confirmed_bookings": app.state.booking_ledger.list_confirmed()}

    @app.get("/metrics/summary")
    def metrics_summary() -> dict:
        return app.state.metrics.summary()

    @app.get("/metrics/prometheus")
    def metrics_prometheus() -> PlainTextResponse:
        return PlainTextResponse(app.state.metrics.prometheus_text())

    @app.get("/security/config")
    def security_config() -> dict:
        return {
            "api_key_enabled": bool(os.getenv("MARKETPLACE_API_KEY", "").strip()),
            "rate_limit": {"limit": app.state.rate_limiter.limit, "window_seconds": app.state.rate_limiter.window_seconds},
            "guardrails": [
                "typed handoff envelopes",
                "protocol/target validation",
                "zipcode validation",
                "problem length cap",
                "PII redaction before memory persistence",
                "optional API key auth",
                "in-memory rate limiting",
            ],
        }

    return app


app = create_app()
