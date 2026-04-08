# One-pager: design choices

## Problem framing

The target use case is a **home-services agent marketplace** with one narrow operational lane: the customer describes a problem, the coordinator routes **plumbing** jobs to a plumbing marketplace, and the system escalates to a **human dispatcher** when it cannot complete the booking. The assignment explicitly asked for **structured handoffs** rather than chat-history coordination, so the design centers on typed messages and deterministic control flow.

## Core flow

1. The customer submits a request through the API or Streamlit UI.
2. The coordinator normalizes the text and classifies the problem.
3. If the category is not plumbing, the request is escalated to a human.
4. If it is plumbing, the coordinator ranks matching providers.
5. Booking requests are sent in parallel using a structured **API** or **MCP** handoff.
6. The best successful booking is chosen.
7. If nobody can take the job, a human dispatcher is notified.
8. The customer gets a localized response.

## Why LangGraph

I used **LangGraph** because the system is a workflow, not an open-ended chat. The graph makes the state transitions explicit: intake, route, provider search, parallel booking, finalize, or escalate. That makes the system easier to test and easier to explain in an interview.

## Why structured handoffs instead of chat history

Every agent-to-agent message uses a typed contract:
- `HandoffEnvelope` for coordinator-to-provider and provider-to-coordinator communication
- `EscalationRequest` / `EscalationResult` for the human fallback
- JSON-RPC `tools/call` for MCP providers, carrying the same logical envelope

This keeps agent boundaries clear. A provider does not need prior chat context. It only needs a valid payload. That is a much better fit for reliability, auditability, and future interoperability.

## Why support both API and MCP

 I intentionally support both because marketplaces often integrate with heterogeneous partners. Some plumbing businesses may expose a normal HTTP endpoint, while others may expose tools behind an MCP-compatible interface. The coordinator logic stays the same because both adapters consume the same booking intent.

## Why the system changes at 10 businesses

At one provider, routing is basically just validation plus a direct handoff. At **10 providers**, the problem changes:
- the coordinator has to choose *which* businesses are worth trying
- latency matters, so sequential booking becomes wasteful
- multiple providers may accept the same job, so selection must be explainable
- slot conflicts become real, so tentative holds and confirmation matter

That is why the repo includes:
- a **10-business directory** with different ZIP coverage, schedules, ratings, response times, emergency support, and protocol types
- **provider scoring** so the coordinator can justify the order
- **parallel fan-out** so total latency is bounded by the slowest relevant provider rather than the sum of all providers
- a **booking ledger** so the same provider/time slot is not double-booked

## Human fallback

Human escalation happens in two important cases:
- the problem is not plumbing, such as an electrical issue
- the request is plumbing, but no provider has a workable slot

That keeps the system honest. It does not hallucinate a booking just to stay fully automated.

## UI translation layer

The frontend and API accept a `language` field and return localized customer-facing messages. I kept this lightweight on purpose. It is a translation and normalization layer, not a separate reasoning agent.

## Demo coverage

The repo includes transcripts for the required scenarios:
- happy path
- wrong category
- no availability
- human escalation for a vague request
- bonus scenario: Spanish emergency request routed through an MCP provider

## Further Improvements Suggested:

If the marketplace kept growing, I would move provider config and calendars into a database, replace thread-based fan-out with async I/O plus deadlines, add idempotency keys to provider booking calls, and persist traces plus escalation queues in durable storage. In our case, the good part is that **handoff contract does not need to change**. The internal infrastructure can evolve while the inter-agent protocol stays stable.

## Optional supporting features kept in the repo

I have introduced some limited features like memory, metrics, and guardrails because they make the system easier to inspect and safer. These features can be evolved by integrating with other 3rd party tools.