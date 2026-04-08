from __future__ import annotations

from fastapi.testclient import TestClient

from agent_marketplace.app import create_app
from agent_marketplace.schemas import HandoffEnvelope, HandoffType, Protocol


def test_directory_exposes_ten_businesses_and_parallel_routing_metadata():
    client = TestClient(create_app())
    health = client.get("/health").json()
    providers = client.get("/providers").json()["providers"]
    assert health["provider_count"] == 10
    assert health["routing"] == "parallel_scored_fanout"
    assert health["memory_backend"] in {"local_vector", "chroma"}
    assert len(providers) == 10




def test_demo_registry_contains_required_submission_scenarios():
    client = TestClient(create_app())
    scenarios = client.get("/demo/scenarios").json()["scenarios"]
    assert {
        "happy_path",
        "wrong_category",
        "no_availability",
        "human_escalation",
        "bonus_emergency_mcp_es",
    }.issubset(set(scenarios))


def test_happy_path_books_top_scored_provider():
    client = TestClient(create_app())
    response = client.post(
        "/marketplace/submit",
        json={
            "customer_name": "Ava",
            "language": "en",
            "problem_text": "There is a leak under my kitchen sink.",
            "zipcode": "14214",
            "preferred_day": "monday",
            "preferred_time": "09:00",
            "urgency": "normal",
        },
    )
    assert response.status_code == 200
    body = response.json()
    assert body["status"] == "booked"
    assert body["provider"] == "Buffalo Flow Plumbing"
    assert body["scheduled_for"] == "monday 09:00"
    assert body["ranked_providers"][0]["provider_id"] == "buffaloflow"
    assert body["provider_attempts"][0]["rank"] == 1
    assert any(event["direction"] == "parallel_dispatch" for event in body["audit_events"])


def test_wrong_category_escalates_to_human():
    client = TestClient(create_app())
    response = client.post(
        "/marketplace/submit",
        json={
            "customer_name": "Ben",
            "language": "en",
            "problem_text": "My breaker keeps tripping and the hallway outlet is dead.",
            "zipcode": "14214",
        },
    )
    body = response.json()
    assert body["status"] == "escalated"
    assert body["category"] == "electrical"
    assert "did not send it to a plumbing business" in body["localized_message"]


def test_no_availability_escalates_after_parallel_try_of_all_matching_providers():
    client = TestClient(create_app())
    response = client.post(
        "/marketplace/submit",
        json={
            "customer_name": "Cara",
            "language": "en",
            "problem_text": "My toilet is clogged and overflowing.",
            "zipcode": "14214",
            "preferred_day": "friday",
            "preferred_time": "20:00",
            "urgency": "normal",
        },
    )
    body = response.json()
    assert body["status"] == "escalated"
    assert body["human_ticket_id"].startswith("HUM-")
    assert len(body["provider_attempts"]) == 9
    assert all(attempt["status"] == "no_availability" for attempt in body["provider_attempts"])
    ranking_events = [event for event in body["audit_events"] if event["direction"] == "ranking"]
    assert ranking_events and ranking_events[0]["candidate_count"] == 9


def test_human_escalation_for_low_confidence_problem():
    client = TestClient(create_app())
    response = client.post(
        "/marketplace/submit",
        json={
            "customer_name": "Dev",
            "language": "en",
            "problem_text": "Something is wrong at home and I need help.",
            "zipcode": "14214",
        },
    )
    body = response.json()
    assert body["status"] == "escalated"
    assert body["category"] == "unknown"


def test_bonus_emergency_uses_mcp_provider_and_translates():
    client = TestClient(create_app())
    response = client.post(
        "/marketplace/submit",
        json={
            "customer_name": "Elena",
            "language": "es",
            "problem_text": "Tengo una fuga en la tuberia del baño y necesito ayuda urgente.",
            "zipcode": "60601",
            "urgency": "emergency",
        },
    )
    body = response.json()
    assert body["status"] == "booked"
    assert body["provider"] == "RapidRooter"
    assert body["localized_message"].startswith("Reservado con RapidRooter")
    assert body["ranked_providers"][0]["provider_id"] == "rapidrooter"
    assert any(event.get("protocol") == "mcp" for event in body["audit_events"])


def test_provider_endpoints_accept_structured_api_and_mcp_handoffs():
    client = TestClient(create_app())
    envelope = HandoffEnvelope(
        protocol=Protocol.API,
        from_agent="coordinator",
        to_agent="pipepro",
        handoff_type=HandoffType.BOOK_JOB_REQUEST,
        payload={
            "customer_name": "Ava",
            "problem_summary": "kitchen sink leak",
            "zipcode": "14214",
            "preferred_day": "monday",
            "preferred_time": "09:00",
            "urgency": "normal",
        },
    )
    api_response = client.post("/providers/pipepro/handoff", json=envelope.model_dump())
    assert api_response.status_code == 200
    assert api_response.json()["payload"]["status"] == "booked"

    mcp_response = client.post(
        "/providers/rapidrooter/mcp",
        json={
            "jsonrpc": "2.0",
            "id": "1",
            "method": "tools/call",
            "params": {"name": "book_job", "arguments": {"envelope": envelope.model_copy(update={"protocol": Protocol.MCP, "to_agent": "rapidrooter"}).model_dump()}},
        },
    )
    assert mcp_response.status_code == 200
    assert mcp_response.json()["result"]["envelope"]["payload"]["status"] == "booked"


def test_memory_and_metrics_are_populated_after_repeat_request():
    client = TestClient(create_app())
    payload = {
        "customer_name": "Ava",
        "language": "en",
        "problem_text": "There is a leak under my kitchen sink.",
        "zipcode": "14214",
        "preferred_day": "monday",
        "preferred_time": "09:00",
        "urgency": "normal",
    }
    first = client.post("/marketplace/submit", json=payload)
    assert first.status_code == 200
    second = client.post("/marketplace/submit", json=payload)
    assert second.status_code == 200
    body = second.json()
    assert len(body["memory_hits"]) >= 1
    assert body["memory_hits"][0]["provider_id"] == "buffaloflow"
    memory_stats = client.get("/memory/stats").json()
    metrics = client.get("/metrics/summary").json()
    assert memory_stats["count"] >= 2
    assert metrics["request_count"] >= 2
    assert metrics["memory_reads"] >= 1
    assert metrics["memory_writes"] >= 2


def test_guardrails_reject_handoff_target_mismatch():
    client = TestClient(create_app())
    envelope = HandoffEnvelope(
        protocol=Protocol.API,
        from_agent="coordinator",
        to_agent="wrong-target",
        handoff_type=HandoffType.BOOK_JOB_REQUEST,
        payload={
            "customer_name": "Ava",
            "problem_summary": "kitchen sink leak",
            "zipcode": "14214",
            "preferred_day": "monday",
            "preferred_time": "09:00",
            "urgency": "normal",
        },
    )
    response = client.post("/providers/pipepro/handoff", json=envelope.model_dump())
    assert response.status_code == 400
    assert response.json()["detail"] == "Handoff target mismatch"


def test_exact_slot_is_not_double_booked_for_same_provider():
    client = TestClient(create_app())
    payload = {
        "customer_name": "Ava",
        "language": "en",
        "problem_text": "There is a leak under my kitchen sink.",
        "zipcode": "14214",
        "preferred_day": "monday",
        "preferred_time": "09:00",
        "urgency": "normal",
    }
    first = client.post("/marketplace/submit", json=payload)
    assert first.status_code == 200
    assert first.json()["provider"] == "Buffalo Flow Plumbing"

    second = client.post("/marketplace/submit", json=payload)
    assert second.status_code == 200
    body = second.json()
    assert body["status"] == "booked"
    assert body["provider"] != "Buffalo Flow Plumbing"

    bookings = client.get("/bookings").json()["confirmed_bookings"]
    buffalo_nine = [item for item in bookings if item["provider_id"] == "buffaloflow" and item["slot"] == "monday 09:00"]
    assert len(buffalo_nine) == 1


def test_submit_validation_rejects_bad_zip_and_time_without_day():
    client = TestClient(create_app())
    response = client.post(
        "/marketplace/submit",
        json={
            "customer_name": "A",
            "language": "en",
            "problem_text": "short",
            "zipcode": "14A",
            "preferred_time": "09:00",
            "urgency": "normal",
        },
    )
    assert response.status_code == 422
