# ServiceCircuit

**An agent marketplace for home services**.

A customer describes a home problem, a **coordinator agent** classifies it, routes **plumbing** jobs to a marketplace of 10 plumbing businesses using **structured handoffs** instead of chat history, and falls back to a **human dispatcher** when the system cannot complete the job automatically.

The repo includes:
- a **FastAPI** backend
- a **Streamlit** demo UI
- both **API** and **MCP-style** provider handoffs
- **parallel booking fan-out** with provider scoring
- demo transcripts for the required scenarios
- a 1-pager describing design choices and what changes at 10 businesses

## What this submission demonstrates

Required behaviors:
- happy path
- wrong category
- no availability
- human escalation
- one bonus scenario: **Spanish emergency request routed through an MCP provider**

Core design choices:
- **structured agent handoffs** with typed payloads
- **LangGraph orchestration** for explicit control flow
- **10-business provider simulation** instead of a single hard-coded vendor
- **parallel routing + ranking** so the coordinator can choose the best successful booking
- **human fallback** for unsupported or unfulfillable requests
- a small **UI translation layer** for English, Spanish, and Hindi


## Architecture

```
flowchart TB
    customer["Customer UI"] --> submit["/marketplace/submit"]
    submit --> coordinator["LangGraph Coordinator"]
    coordinator --> rank["Score and rank providers"]
    rank --> parallel["Parallel booking fan-out"]
    parallel -- API envelope --> api_provider["API providers"]
    parallel -- MCP tools/call --> mcp_provider["MCP providers"]
    api_provider --> choose["Select highest-ranked successful booking"]
    mcp_provider --> choose
    choose --> customer
    choose -- Escalation envelope --> human["Human dispatcher"]
    human --> customer
```
![Architecture Diagram](AgentFlowchart.png)


## Repo layout

```text
agent_marketplace/
  app.py              # FastAPI app and endpoints
  audit.py            # per-trace audit log store
  directory.py        # provider registry and scoring
  graph.py            # coordinator workflow
  memory.py           # optional retrieval memory backend
  observability.py    # metrics aggregation
  schemas.py          # shared typed contracts
  security.py         # validation, rate limiting, PII redaction
  services.py         # provider runtime + human dispatcher
  translation.py      # UI-facing language normalization/messages
demo/
  run_demo.py         # emits markdown transcripts for the required scenarios
  transcripts.md      # scenario transcripts
  test_transcripts.md # pytest transcript + demo run transcript
docs/
  one_pager.md        # design choices and scale note for 10 businesses
  repo_audit.md       # file-by-file keep/remove audit
streamlit_app.py      # demo frontend
main.py               # uvicorn entrypoint
tests/
  test_marketplace.py # API and behavior tests
```

## Run locally

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
pytest -q
uvicorn main:app --reload
```

Run the UI:

```bash
streamlit run streamlit_app.py
```

![ServiceCircuit UI](ServiceCircuitUI.png)

## Example request

```bash
curl -X POST http://127.0.0.1:8000/marketplace/submit   -H "content-type: application/json"   -d '{
    "customer_name": "Ava",
    "language": "en",
    "problem_text": "There is a leak under my kitchen sink.",
    "zipcode": "14214",
    "preferred_day": "monday",
    "preferred_time": "09:00",
    "urgency": "normal"
  }'
```

## Run with Docker Compose

```bash
docker compose up --build
```

Then open:

- FastAPI: `http://127.0.0.1:8000/docs`
- Streamlit: `http://127.0.0.1:8501`

## Submission artifacts

- design note: `docs/one_pager.md`
- file audit: `docs/repo_audit.md`
- scenario transcripts: `demo/transcripts.md`
- test transcript: `demo/test_transcripts.md`


## Booking conflict prevention

We keep a confirmed booking ledger. During parallel routing, providers place tentative holds. After the coordinator chooses the best successful provider, that slot is confirmed and the losing holds are released. This prevents the same provider/time slot from being allocated twice.


## Notes on optional modules

Added more features like  `memory.py`, `observability.py`, and `security.py`.
- **memory** adds a small historical routing signal
- **observability** makes traces and aggregate metrics reviewable
- **security** validates handoffs and prevents obviously bad writes

 