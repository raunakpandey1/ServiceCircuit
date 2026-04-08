from __future__ import annotations

from typing import Any

import streamlit as st
from fastapi.testclient import TestClient

from agent_marketplace.app import create_app

st.set_page_config(page_title="ServiceCircuit", page_icon="🛠️", layout="wide")

SCENARIO_LABELS = {
    "happy_path": "Happy path",
    "wrong_category": "Wrong category",
    "no_availability": "No availability",
    "human_escalation": "Human escalation",
    "bonus_emergency_mcp_es": "Bonus: Spanish emergency through MCP",
}
DAYS = ["", "today", "monday", "tuesday", "wednesday", "thursday", "friday", "saturday", "sunday"]
TIMES = ["", "08:00", "09:00", "10:00", "11:00", "12:00", "13:00", "14:00", "15:00", "16:00", "17:00", "18:00", "19:00", "20:00"]


@st.cache_resource
def get_test_client() -> TestClient:
    return TestClient(create_app())


def load_backend():
    client = get_test_client()

    def get_json(path: str, params: dict[str, Any] | None = None) -> dict[str, Any]:
        response = client.get(path, params=params)
        response.raise_for_status()
        return response.json()

    def submit(payload: dict[str, Any]):
        return client.post("/marketplace/submit", json=payload)

    return {
        "health": get_json("/health"),
        "providers": get_json("/providers").get("providers", []),
        "scenarios": get_json("/demo/scenarios").get("scenarios", {}),
        "submit": submit,
        "trace": lambda trace_id: get_json(f"/traces/{trace_id}"),
        "metrics": lambda: get_json("/metrics/summary"),
        "memory_stats": lambda: get_json("/memory/stats"),
        "memory_records": lambda: get_json("/memory/records", {"limit": 20}),
        "memory_search": lambda q, zipcode=None, category=None: get_json("/memory/search", {"q": q, "zipcode": zipcode, "category": category}),
        "security": lambda: get_json("/security/config"),
        "bookings": lambda: get_json("/bookings"),
    }


def validate_form(payload: dict[str, Any]) -> list[str]:
    errors: list[str] = []
    if len(payload["customer_name"].strip()) < 2:
        errors.append("Customer name must be at least 2 characters.")
    if len(payload["problem_text"].strip()) < 10:
        errors.append("Describe the problem in at least 10 characters.")
    zipcode = payload["zipcode"].strip()
    if not (zipcode.isdigit() and len(zipcode) == 5):
        errors.append("ZIP code must be exactly 5 digits.")
    if payload.get("preferred_time") and not payload.get("preferred_day"):
        errors.append("Choose a preferred day when a preferred time is selected.")
    return errors


def render_result(result: dict[str, Any]) -> None:
    if result.get("status") == "booked":
        st.success(result.get("localized_message", "Booked"))
    else:
        st.warning(result.get("localized_message", "Escalated"))

    left, middle, right, extra = st.columns(4)
    left.metric("Status", result.get("status", "unknown"))
    middle.metric("Category", result.get("category", "-"))
    right.metric("Trace ID", result.get("trace_id", "-")[:8])
    extra.metric("Candidates", len(result.get("ranked_providers", [])))

    if result.get("provider"):
        st.info(f"**Provider:** {result['provider']}\n\n**Scheduled for:** {result.get('scheduled_for', '-')}")
    if result.get("human_ticket_id"):
        st.info(f"**Human ticket:** {result['human_ticket_id']}")

    if result.get("memory_hits"):
        with st.expander("Retrieved memory", expanded=True):
            st.dataframe(result["memory_hits"], use_container_width=True)

    if result.get("ranked_providers"):
        with st.expander("Provider ranking", expanded=True):
            st.dataframe(result["ranked_providers"], use_container_width=True)

    if result.get("provider_attempts"):
        with st.expander("Parallel provider attempts", expanded=True):
            st.dataframe(result["provider_attempts"], use_container_width=True)

    with st.expander("Structured handoff trace", expanded=False):
        for index, event in enumerate(result.get("audit_events", []), start=1):
            title = f"{index}. {event.get('direction', 'event').title()}"
            protocol = event.get("protocol") or event.get("envelope", {}).get("protocol", "api")
            st.markdown(f"**{title}** · protocol `{protocol}`")
            st.json(event)


def run() -> None:
    st.title("ServiceCircuit")
    st.write("An multi-agent system that processes customer requests, assigns jobs, and adapts dynamically when things go wrong.")

    backend = load_backend()
    health = backend["health"]
    providers = backend["providers"]
    scenarios = backend["scenarios"]

    
    tab_submit, tab_scenarios, tab_providers, tab_trace, tab_memory, tab_bookings, tab_metrics, tab_security = st.tabs(
        ["Submit request", "Run scenarios", "Providers", "Trace lookup", "Memory", "Bookings", "Observability", "Security"]
    )

    with tab_submit:
        preset = st.selectbox("Start from a preset", ["Custom"] + list(scenarios.keys()), format_func=lambda x: SCENARIO_LABELS.get(x, x) if x != "Custom" else x)
        payload = dict(scenarios.get(preset, {})) if preset != "Custom" else {}
        with st.form("request_form"):
            col1, col2 = st.columns(2)
            customer_name = col1.text_input("Customer name", value=payload.get("customer_name", "Ava"))
            langs = ["en", "es", "hi"]
            language = col2.selectbox("Language", langs, index=langs.index(payload.get("language", "en")))
            problem_text = st.text_area("Describe the home problem", value=payload.get("problem_text", "There is a leak under my kitchen sink."), height=120, help="Be specific so the coordinator can classify and route the request accurately.")
            col3, col4, col5 = st.columns(3)
            zipcode = col3.text_input("ZIP code", value=payload.get("zipcode", "14214"), max_chars=5)
            preferred_day = col4.selectbox("Preferred day", DAYS, index=DAYS.index(payload.get("preferred_day", "") or ""))
            preferred_time = col5.selectbox("Preferred time", TIMES, index=TIMES.index(payload.get("preferred_time", "") or ""))
            urgency = st.radio("Urgency", ["Normal", "Emergency"], index=0 if payload.get("urgency", "normal") == "normal" else 1, horizontal=True)
            submitted = st.form_submit_button("Submit", use_container_width=True)
        if submitted:
            request_payload = {
                "customer_name": customer_name,
                "language": language,
                "problem_text": problem_text,
                "zipcode": zipcode,
                "preferred_day": preferred_day or None,
                "preferred_time": preferred_time or None,
                "urgency": urgency,
            }
            errors = validate_form(request_payload)
            if errors:
                for error in errors:
                    st.error(error)
            else:
                response = backend["submit"](request_payload)
                if response.status_code >= 400:
                    detail = response.json().get("detail", response.text)
                    st.error(f"Submission failed: {detail}")
                else:
                    result = response.json()
                    st.session_state["last_trace_id"] = result.get("trace_id")
                    render_result(result)

    with tab_scenarios:
        selected = st.multiselect("Choose scenarios", list(scenarios.keys()), default=list(scenarios.keys()), format_func=lambda x: SCENARIO_LABELS.get(x, x))
        if st.button("Run selected scenarios", use_container_width=True):
            rows = []
            for key in selected:
                response = backend["submit"](scenarios[key])
                result = response.json()
                rows.append({
                    "scenario": SCENARIO_LABELS.get(key, key),
                    "status": result.get("status"),
                    "category": result.get("category"),
                    "provider": result.get("provider") or "-",
                    "ticket": result.get("human_ticket_id") or "-",
                    "memory_hits": len(result.get("memory_hits", [])),
                    "trace_id": result.get("trace_id"),
                })
            st.dataframe(rows, use_container_width=True)
            if rows:
                st.session_state["last_trace_id"] = rows[-1]["trace_id"]

    with tab_providers:
        st.dataframe(providers, use_container_width=True)

    with tab_trace:
        trace_id = st.text_input("Trace ID", value=st.session_state.get("last_trace_id", ""))
        if st.button("Load trace") and trace_id:
            st.json(backend["trace"](trace_id))

    with tab_memory:
        st.subheader("Marketplace memory")
        stats = backend["memory_stats"]()
        st.json(stats)
        st.markdown("**Recent stored records**")
        st.dataframe(backend["memory_records"]().get("records", []), use_container_width=True)
        q = st.text_input("Search similar past cases", value="kitchen sink leak in 14214")
        zipcode = st.text_input("Memory ZIP filter", value="14214")
        if st.button("Search memory"):
            hits = backend["memory_search"](q, zipcode or None, "plumbing").get("hits", [])
            st.dataframe(hits, use_container_width=True)

    with tab_bookings:
        st.subheader("Confirmed bookings")
        st.caption("A confirmed slot cannot be allocated twice for the same provider and time window.")
        st.dataframe(backend["bookings"]().get("confirmed_bookings", []), use_container_width=True)

    with tab_metrics:
        st.subheader("Monitoring & observability")
        st.json(backend["metrics"]())

    with tab_security:
        st.subheader("Security & guardrails")
        st.json(backend["security"]())
        st.info("This demo includes typed handoffs, protocol/target validation, ZIP validation, problem-length caps, PII redaction before memory persistence, optional API-key auth, and rate limiting.")


if __name__ == "__main__":
    run()
