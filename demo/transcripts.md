# Demo transcripts

These transcripts show the five assignment scenarios running against the local app.

## happy_path

### request
```json
{
  "customer_name": "Ava",
  "language": "en",
  "problem_text": "There is a leak under my kitchen sink.",
  "zipcode": "14214",
  "preferred_day": "monday",
  "preferred_time": "09:00",
  "urgency": "normal"
}
```

### response
```json
{
  "trace_id": "cf889d2b-055d-44a3-b214-ac4620999053",
  "status": "booked",
  "category": "plumbing",
  "provider": "Buffalo Flow Plumbing",
  "scheduled_for": "monday 09:00",
  "human_ticket_id": null,
  "localized_message": "Booked with Buffalo Flow Plumbing for monday 09:00.",
  "ranked_providers": [
    {
      "provider_id": "buffaloflow",
      "provider_name": "Buffalo Flow Plumbing",
      "protocol": "api",
      "score": 163.0,
      "rank": 1,
      "match_reasons": [
        "priority tier 1",
        "rating 4.9",
        "response 18m",
        "serves requested ZIP",
        "has slots on monday",
        "matches requested service window"
      ],
      "supports_emergency": true,
      "response_minutes": 18,
      "rating": 4.9,
      "priority": 1
    },
    {
      "provider_id": "rapidrooter",
      "provider_name": "RapidRooter",
      "protocol": "mcp",
      "score": 157.5,
      "rank": 2,
      "match_reasons": [
        "priority tier 4",
        "rating 4.8",
        "response 15m",
        "serves requested ZIP",
        "has slots on monday",
        "matches requested service window"
      ],
      "supports_emergency": true,
      "response_minutes": 15,
      "rating": 4.8,
      "priority": 4
    },
    {
      "provider_id": "pipepro",
      "provider_name": "PipePro Plumbing",
      "protocol": "api",
      "score": 156.0,
      "rank": 3,
      "match_reasons": [
        "priority tier 2",
        "rating 4.8",
        "response 26m",
        "serves requested ZIP",
        "has slots on monday",
        "matches requested service window"
      ],
      "supports_emergency": false,
      "response_minutes": 26,
      "rating": 4.8,
      "priority": 2
    },
    {
      "provider_id": "precisiondrain",
      "provider_name": "Precision Drain & Pipe",
      "protocol": "api",
      "score": 155.0,
      "rank": 4,
      "match_reasons": [
        "priority tier 3",
        "rating 4.7",
        "response 22m",
        "serves requested ZIP",
        "has slots on monday",
        "matches requested service window"
      ],
      "supports_emergency": true,
      "response_minutes": 22,
      "rating": 4.7,
      "priority": 3
    },
    {
      "provider_id": "aquadoc",
      "provider_name": "AquaDoc Home Plumbing",
      "protocol": "api",
      "score": 147.0,
      "rank": 5,
      "match_reasons": [
        "priority tier 4",
        "rating 4.6",
        "response 32m",
        "serves requested ZIP",
        "has slots on monday",
        "matches requested service window"
      ],
      "supports_emergency": false,
      "response_minutes": 32,
      "rating": 4.6,
      "priority": 4
    },
    {
      "provider_id": "northstar",
      "provider_name": "NorthStar Plumbing",
      "protocol": "mcp",
      "score": 147.0,
      "rank": 6,
      "match_reasons": [
        "priority tier 5",
        "rating 4.6",
        "response 28m",
        "serves requested ZIP",
        "has slots on monday",
        "matches requested service window"
      ],
      "supports_emergency": true,
      "response_minutes": 28,
      "rating": 4.6,
      "priority": 5
    },
    {
      "provider_id": "clogbusters",
      "provider_name": "ClogBusters Co.",
      "protocol": "mcp",
      "score": 137.0,
      "rank": 7,
      "match_reasons": [
        "priority tier 6",
        "rating 4.4",
        "response 40m",
        "serves requested ZIP",
        "has slots on monday",
        "matches requested service window"
      ],
      "supports_emergency": false,
      "response_minutes": 40,
      "rating": 4.4,
      "priority": 6
    },
    {
      "provider_id": "drainhero",
      "provider_name": "DrainHero Services",
      "protocol": "api",
      "score": 78.0,
      "rank": 8,
      "match_reasons": [
        "priority tier 7",
        "rating 4.3",
        "response 42m",
        "serves requested ZIP",
        "does not match requested window"
      ],
      "supports_emergency": false,
      "response_minutes": 42,
      "rating": 4.3,
      "priority": 7
    },
    {
      "provider_id": "lakesidepipes",
      "provider_name": "Lakeside Pipes",
      "protocol": "api",
      "score": 71.0,
      "rank": 9,
      "match_reasons": [
        "priority tier 8",
        "rating 4.2",
        "response 50m",
        "serves requested ZIP",
        "does not match requested window"
      ],
      "supports_emergency": false,
      "response_minutes": 50,
      "rating": 4.2,
      "priority": 8
    }
  ],
  "provider_attempts": [
    {
      "provider_id": "buffaloflow",
      "provider_name": "Buffalo Flow Plumbing",
      "protocol": "api",
      "score": 163.0,
      "rank": 1,
      "status": "booked",
      "scheduled_for": "monday 09:00",
      "reason": "Tentative slot held for final coordinator confirmation."
    },
    {
      "provider_id": "rapidrooter",
      "provider_name": "RapidRooter",
      "protocol": "mcp",
      "score": 157.5,
      "rank": 2,
      "status": "booked",
      "scheduled_for": "monday 09:00",
      "reason": "Tentative slot held for final coordinator confirmation."
    },
    {
      "provider_id": "pipepro",
      "provider_name": "PipePro Plumbing",
      "protocol": "api",
      "score": 156.0,
      "rank": 3,
      "status": "booked",
      "scheduled_for": "monday 09:00",
      "reason": "Tentative slot held for final coordinator confirmation."
    },
    {
      "provider_id": "precisiondrain",
      "provider_name": "Precision Drain & Pipe",
      "protocol": "api",
      "score": 155.0,
      "rank": 4,
      "status": "booked",
      "scheduled_for": "monday 09:00",
      "reason": "Tentative slot held for final coordinator confirmation."
    },
    {
      "provider_id": "aquadoc",
      "provider_name": "AquaDoc Home Plumbing",
      "protocol": "api",
      "score": 147.0,
      "rank": 5,
      "status": "booked",
      "scheduled_for": "monday 09:00",
      "reason": "Tentative slot held for final coordinator confirmation."
    },
    {
      "provider_id": "northstar",
      "provider_name": "NorthStar Plumbing",
      "protocol": "mcp",
      "score": 147.0,
      "rank": 6,
      "status": "booked",
      "scheduled_for": "monday 09:00",
      "reason": "Tentative slot held for final coordinator confirmation."
    },
    {
      "provider_id": "clogbusters",
      "provider_name": "ClogBusters Co.",
      "protocol": "mcp",
      "score": 137.0,
      "rank": 7,
      "status": "booked",
      "scheduled_for": "monday 09:00",
      "reason": "Tentative slot held for final coordinator confirmation."
    },
    {
      "provider_id": "drainhero",
      "provider_name": "DrainHero Services",
      "protocol": "api",
      "score": 78.0,
      "rank": 8,
      "status": "no_availability",
      "scheduled_for": null,
      "reason": "No matching availability for the requested service window."
    },
    {
      "provider_id": "lakesidepipes",
      "provider_name": "Lakeside Pipes",
      "protocol": "api",
      "score": 71.0,
      "rank": 9,
      "status": "no_availability",
      "scheduled_for": null,
      "reason": "No matching availability for the requested service window."
    }
  ],
  "memory_hits": [],
  "audit_events": [
    {
      "direction": "route",
      "category": "plumbing",
      "confidence": 0.8500000000000001,
      "reason": "Detected plumbing keywords."
    },
    {
      "direction": "memory_lookup",
      "engine": "local_vector",
      "hit_count": 0,
      "hits": []
    },
    {
      "direction": "ranking",
      "strategy": "parallel_fanout_with_scoring_and_memory",
      "candidate_count": 9,
      "ranked_candidates": [
        {
          "provider_id": "buffaloflow",
          "provider_name": "Buffalo Flow Plumbing",
          "protocol": "api",
          "score": 163.0,
          "match_reasons": [
            "priority tier 1",
            "rating 4.9",
            "response 18m",
            "serves requested ZIP",
            "has slots on monday",
            "matches requested service window"
          ],
          "supports_emergency": true,
          "response_minutes": 18,
          "rating": 4.9,
          "priority": 1,
          "rank": 1
        },
        {
          "provider_id": "rapidrooter",
          "provider_name": "RapidRooter",
          "protocol": "mcp",
          "score": 157.5,
          "match_reasons": [
            "priority tier 4",
            "rating 4.8",
            "response 15m",
            "serves requested ZIP",
            "has slots on monday",
            "matches requested service window"
          ],
          "supports_emergency": true,
          "response_minutes": 15,
          "rating": 4.8,
          "priority": 4,
          "rank": 2
        },
        {
          "provider_id": "pipepro",
          "provider_name": "PipePro Plumbing",
          "protocol": "api",
          "score": 156.0,
          "match_reasons": [
            "priority tier 2",
            "rating 4.8",
            "response 26m",
            "serves requested ZIP",
            "has slots on monday",
            "matches requested service window"
          ],
          "supports_emergency": false,
          "response_minutes": 26,
          "rating": 4.8,
          "priority": 2,
          "rank": 3
        },
        {
          "provider_id": "precisiondrain",
          "provider_name": "Precision Drain & Pipe",
          "protocol": "api",
          "score": 155.0,
          "match_reasons": [
            "priority tier 3",
            "rating 4.7",
            "response 22m",
            "serves requested ZIP",
            "has slots on monday",
            "matches requested service window"
          ],
          "supports_emergency": true,
          "response_minutes": 22,
          "rating": 4.7,
          "priority": 3,
          "rank": 4
        },
        {
          "provider_id": "aquadoc",
          "provider_name": "AquaDoc Home Plumbing",
          "protocol": "api",
          "score": 147.0,
          "match_reasons": [
            "priority tier 4",
            "rating 4.6",
            "response 32m",
            "serves requested ZIP",
            "has slots on monday",
            "matches requested service window"
          ],
          "supports_emergency": false,
          "response_minutes": 32,
          "rating": 4.6,
          "priority": 4,
          "rank": 5
        },
        {
          "provider_id": "northstar",
          "provider_name": "NorthStar Plumbing",
          "protocol": "mcp",
          "score": 147.0,
          "match_reasons": [
            "priority tier 5",
            "rating 4.6",
            "response 28m",
            "serves requested ZIP",
            "has slots on monday",
            "matches requested service window"
          ],
          "supports_emergency": true,
          "response_minutes": 28,
          "rating": 4.6,
          "priority": 5,
          "rank": 6
        },
        {
          "provider_id": "clogbusters",
          "provider_name": "ClogBusters Co.",
          "protocol": "mcp",
          "score": 137.0,
          "match_reasons": [
            "priority tier 6",
            "rating 4.4",
            "response 40m",
            "serves requested ZIP",
            "has slots on monday",
            "matches requested service window"
          ],
          "supports_emergency": false,
          "response_minutes": 40,
          "rating": 4.4,
          "priority": 6,
          "rank": 7
        },
        {
          "provider_id": "drainhero",
          "provider_name": "DrainHero Services",
          "protocol": "api",
          "score": 78.0,
          "match_reasons": [
            "priority tier 7",
            "rating 4.3",
            "response 42m",
            "serves requested ZIP",
            "does not match requested window"
          ],
          "supports_emergency": false,
          "response_minutes": 42,
          "rating": 4.3,
          "priority": 7,
          "rank": 8
        },
        {
          "provider_id": "lakesidepipes",
          "provider_name": "Lakeside Pipes",
          "protocol": "api",
          "score": 71.0,
          "match_reasons": [
            "priority tier 8",
            "rating 4.2",
            "response 50m",
            "serves requested ZIP",
            "does not match requested window"
          ],
          "supports_emergency": false,
          "response_minutes": 50,
          "rating": 4.2,
          "priority": 8,
          "rank": 9
        }
      ]
    },
    {
      "direction": "request",
      "envelope": {
        "protocol": "mcp",
        "trace_id": "cf889d2b-055d-44a3-b214-ac4620999053",
        "from_agent": "coordinator",
        "to_agent": "rapidrooter",
        "handoff_type": "book_job_request",
        "payload": {
          "customer_name": "Ava",
          "problem_summary": "there is a leak under my kitchen sink.",
          "zipcode": "14214",
          "preferred_day": "monday",
          "preferred_time": "09:00",
          "urgency": "normal"
        }
      },
      "protocol": "mcp",
      "latency_hint_ms": 150
    },
    {
      "direction": "response",
      "envelope": {
        "protocol": "mcp",
        "trace_id": "cf889d2b-055d-44a3-b214-ac4620999053",
        "from_agent": "rapidrooter",
        "to_agent": "coordinator",
        "handoff_type": "book_job_result",
        "payload": {
          "status": "booked",
          "provider_id": "rapidrooter",
          "provider_name": "RapidRooter",
          "scheduled_for": "monday 09:00",
          "reason": "Tentative slot held for final coordinator confirmation."
        }
      },
      "protocol": "mcp",
      "latency_hint_ms": 150
    },
    {
      "direction": "request",
      "protocol": "api",
      "latency_hint_ms": 180,
      "envelope": {
        "protocol": "api",
        "trace_id": "cf889d2b-055d-44a3-b214-ac4620999053",
        "from_agent": "coordinator",
        "to_agent": "buffaloflow",
        "handoff_type": "book_job_request",
        "payload": {
          "customer_name": "Ava",
          "problem_summary": "there is a leak under my kitchen sink.",
          "zipcode": "14214",
          "preferred_day": "monday",
          "preferred_time": "09:00",
          "urgency": "normal"
        }
      }
    },
    {
      "direction": "response",
      "protocol": "api",
      "latency_hint_ms": 180,
      "envelope": {
        "protocol": "api",
        "trace_id": "cf889d2b-055d-44a3-b214-ac4620999053",
        "from_agent": "buffaloflow",
        "to_agent": "coordinator",
        "handoff_type": "book_job_result",
        "payload": {
          "status": "booked",
          "provider_id": "buffaloflow",
          "provider_name": "Buffalo Flow Plumbing",
          "scheduled_for": "monday 09:00",
          "reason": "Tentative slot held for final coordinator confirmation."
        }
      }
    },
    {
      "direction": "request",
      "protocol": "api",
      "latency_hint_ms": 220,
      "envelope": {
        "protocol": "api",
        "trace_id": "cf889d2b-055d-44a3-b214-ac4620999053",
        "from_agent": "coordinator",
        "to_agent": "precisiondrain",
        "handoff_type": "book_job_request",
        "payload": {
          "customer_name": "Ava",
          "problem_summary": "there is a leak under my kitchen sink.",
          "zipcode": "14214",
          "preferred_day": "monday",
          "preferred_time": "09:00",
          "urgency": "normal"
        }
      }
    },
    {
      "direction": "response",
      "protocol": "api",
      "latency_hint_ms": 220,
      "envelope": {
        "protocol": "api",
        "trace_id": "cf889d2b-055d-44a3-b214-ac4620999053",
        "from_agent": "precisiondrain",
        "to_agent": "coordinator",
        "handoff_type": "book_job_result",
        "payload": {
          "status": "booked",
          "provider_id": "precisiondrain",
          "provider_name": "Precision Drain & Pipe",
          "scheduled_for": "monday 09:00",
          "reason": "Tentative slot held for final coordinator confirmation."
        }
      }
    },
    {
      "direction": "request",
      "protocol": "api",
      "latency_hint_ms": 260,
      "envelope": {
        "protocol": "api",
        "trace_id": "cf889d2b-055d-44a3-b214-ac4620999053",
        "from_agent": "coordinator",
        "to_agent": "pipepro",
        "handoff_type": "book_job_request",
        "payload": {
          "customer_name": "Ava",
          "problem_summary": "there is a leak under my kitchen sink.",
          "zipcode": "14214",
          "preferred_day": "monday",
          "preferred_time": "09:00",
          "urgency": "normal"
        }
      }
    },
    {
      "direction": "response",
      "protocol": "api",
      "latency_hint_ms": 260,
      "envelope": {
        "protocol": "api",
        "trace_id": "cf889d2b-055d-44a3-b214-ac4620999053",
        "from_agent": "pipepro",
        "to_agent": "coordinator",
        "handoff_type": "book_job_result",
        "payload": {
          "status": "booked",
          "provider_id": "pipepro",
          "provider_name": "PipePro Plumbing",
          "scheduled_for": "monday 09:00",
          "reason": "Tentative slot held for final coordinator confirmation."
        }
      }
    },
    {
      "direction": "request",
      "envelope": {
        "protocol": "mcp",
        "trace_id": "cf889d2b-055d-44a3-b214-ac4620999053",
        "from_agent": "coordinator",
        "to_agent": "northstar",
        "handoff_type": "book_job_request",
        "payload": {
          "customer_name": "Ava",
          "problem_summary": "there is a leak under my kitchen sink.",
          "zipcode": "14214",
          "preferred_day": "monday",
          "preferred_time": "09:00",
          "urgency": "normal"
        }
      },
      "protocol": "mcp",
      "latency_hint_ms": 280
    },
    {
      "direction": "response",
      "envelope": {
        "protocol": "mcp",
        "trace_id": "cf889d2b-055d-44a3-b214-ac4620999053",
        "from_agent": "northstar",
        "to_agent": "coordinator",
        "handoff_type": "book_job_result",
        "payload": {
          "status": "booked",
          "provider_id": "northstar",
          "provider_name": "NorthStar Plumbing",
          "scheduled_for": "monday 09:00",
          "reason": "Tentative slot held for final coordinator confirmation."
        }
      },
      "protocol": "mcp",
      "latency_hint_ms": 280
    },
    {
      "direction": "request",
      "protocol": "api",
      "latency_hint_ms": 320,
      "envelope": {
        "protocol": "api",
        "trace_id": "cf889d2b-055d-44a3-b214-ac4620999053",
        "from_agent": "coordinator",
        "to_agent": "aquadoc",
        "handoff_type": "book_job_request",
        "payload": {
          "customer_name": "Ava",
          "problem_summary": "there is a leak under my kitchen sink.",
          "zipcode": "14214",
          "preferred_day": "monday",
          "preferred_time": "09:00",
          "urgency": "normal"
        }
      }
    },
    {
      "direction": "response",
      "protocol": "api",
      "latency_hint_ms": 320,
      "envelope": {
        "protocol": "api",
        "trace_id": "cf889d2b-055d-44a3-b214-ac4620999053",
        "from_agent": "aquadoc",
        "to_agent": "coordinator",
        "handoff_type": "book_job_result",
        "payload": {
          "status": "booked",
          "provider_id": "aquadoc",
          "provider_name": "AquaDoc Home Plumbing",
          "scheduled_for": "monday 09:00",
          "reason": "Tentative slot held for final coordinator confirmation."
        }
      }
    },
    {
      "direction": "request",
      "protocol": "api",
      "latency_hint_ms": 420,
      "envelope": {
        "protocol": "api",
        "trace_id": "cf889d2b-055d-44a3-b214-ac4620999053",
        "from_agent": "coordinator",
        "to_agent": "drainhero",
        "handoff_type": "book_job_request",
        "payload": {
          "customer_name": "Ava",
          "problem_summary": "there is a leak under my kitchen sink.",
          "zipcode": "14214",
          "preferred_day": "monday",
          "preferred_time": "09:00",
          "urgency": "normal"
        }
      }
    },
    {
      "direction": "response",
      "protocol": "api",
      "latency_hint_ms": 420,
      "envelope": {
        "protocol": "api",
        "trace_id": "cf889d2b-055d-44a3-b214-ac4620999053",
        "from_agent": "drainhero",
        "to_agent": "coordinator",
        "handoff_type": "book_job_result",
        "payload": {
          "status": "no_availability",
          "provider_id": "drainhero",
          "provider_name": "DrainHero Services",
          "scheduled_for": null,
          "reason": "No matching availability for the requested service window."
        }
      }
    },
    {
      "direction": "request",
      "envelope": {
        "protocol": "mcp",
        "trace_id": "cf889d2b-055d-44a3-b214-ac4620999053",
        "from_agent": "coordinator",
        "to_agent": "clogbusters",
        "handoff_type": "book_job_request",
        "payload": {
          "customer_name": "Ava",
          "problem_summary": "there is a leak under my kitchen sink.",
          "zipcode": "14214",
          "preferred_day": "monday",
          "preferred_time": "09:00",
          "urgency": "normal"
        }
      },
      "protocol": "mcp",
      "latency_hint_ms": 400
    },
    {
      "direction": "response",
      "envelope": {
        "protocol": "mcp",
        "trace_id": "cf889d2b-055d-44a3-b214-ac4620999053",
        "from_agent": "clogbusters",
        "to_agent": "coordinator",
        "handoff_type": "book_job_result",
        "payload": {
          "status": "booked",
          "provider_id": "clogbusters",
          "provider_name": "ClogBusters Co.",
          "scheduled_for": "monday 09:00",
          "reason": "Tentative slot held for final coordinator confirmation."
        }
      },
      "protocol": "mcp",
      "latency_hint_ms": 400
    },
    {
      "direction": "request",
      "protocol": "api",
      "latency_hint_ms": 500,
      "envelope": {
        "protocol": "api",
        "trace_id": "cf889d2b-055d-44a3-b214-ac4620999053",
        "from_agent": "coordinator",
        "to_agent": "lakesidepipes",
        "handoff_type": "book_job_request",
        "payload": {
          "customer_name": "Ava",
          "problem_summary": "there is a leak under my kitchen sink.",
          "zipcode": "14214",
          "preferred_day": "monday",
          "preferred_time": "09:00",
          "urgency": "normal"
        }
      }
    },
    {
      "direction": "response",
      "protocol": "api",
      "latency_hint_ms": 500,
      "envelope": {
        "protocol": "api",
        "trace_id": "cf889d2b-055d-44a3-b214-ac4620999053",
        "from_agent": "lakesidepipes",
        "to_agent": "coordinator",
        "handoff_type": "book_job_result",
        "payload": {
          "status": "no_availability",
          "provider_id": "lakesidepipes",
          "provider_name": "Lakeside Pipes",
          "scheduled_for": null,
          "reason": "No matching availability for the requested service window."
        }
      }
    },
    {
      "direction": "parallel_dispatch",
      "provider_count": 9,
      "results": [
        {
          "provider_id": "buffaloflow",
          "provider_name": "Buffalo Flow Plumbing",
          "protocol": "api",
          "score": 163.0,
          "rank": 1,
          "status": "booked",
          "scheduled_for": "monday 09:00",
          "reason": "Tentative slot held for final coordinator confirmation."
        },
        {
          "provider_id": "rapidrooter",
          "provider_name": "RapidRooter",
          "protocol": "mcp",
          "score": 157.5,
          "rank": 2,
          "status": "booked",
          "scheduled_for": "monday 09:00",
          "reason": "Tentative slot held for final coordinator confirmation."
        },
        {
          "provider_id": "pipepro",
          "provider_name": "PipePro Plumbing",
          "protocol": "api",
          "score": 156.0,
          "rank": 3,
          "status": "booked",
          "scheduled_for": "monday 09:00",
          "reason": "Tentative slot held for final coordinator confirmation."
        },
        {
          "provider_id": "precisiondrain",
          "provider_name": "Precision Drain & Pipe",
          "protocol": "api",
          "score": 155.0,
          "rank": 4,
          "status": "booked",
          "scheduled_for": "monday 09:00",
          "reason": "Tentative slot held for final coordinator confirmation."
        },
        {
          "provider_id": "aquadoc",
          "provider_name": "AquaDoc Home Plumbing",
          "protocol": "api",
          "score": 147.0,
          "rank": 5,
          "status": "booked",
          "scheduled_for": "monday 09:00",
          "reason": "Tentative slot held for final coordinator confirmation."
        },
        {
          "provider_id": "northstar",
          "provider_name": "NorthStar Plumbing",
          "protocol": "mcp",
          "score": 147.0,
          "rank": 6,
          "status": "booked",
          "scheduled_for": "monday 09:00",
          "reason": "Tentative slot held for final coordinator confirmation."
        },
        {
          "provider_id": "clogbusters",
          "provider_name": "ClogBusters Co.",
          "protocol": "mcp",
          "score": 137.0,
          "rank": 7,
          "status": "booked",
          "scheduled_for": "monday 09:00",
          "reason": "Tentative slot held for final coordinator confirmation."
        },
        {
          "provider_id": "drainhero",
          "provider_name": "DrainHero Services",
          "protocol": "api",
          "score": 78.0,
          "rank": 8,
          "status": "no_availability",
          "scheduled_for": null,
          "reason": "No matching availability for the requested service window."
        },
        {
          "provider_id": "lakesidepipes",
          "provider_name": "Lakeside Pipes",
          "protocol": "api",
          "score": 71.0,
          "rank": 9,
          "status": "no_availability",
          "scheduled_for": null,
          "reason": "No matching availability for the requested service window."
        }
      ]
    }
  ]
}
```

## wrong_category

### request
```json
{
  "customer_name": "Ben",
  "language": "en",
  "problem_text": "My breaker keeps tripping and the hallway outlet is dead.",
  "zipcode": "14214",
  "urgency": "normal"
}
```

### response
```json
{
  "trace_id": "797e9d5c-8e8e-4b16-899e-e76cde7e3d04",
  "status": "escalated",
  "category": "electrical",
  "provider": null,
  "scheduled_for": null,
  "human_ticket_id": "HUM-DF824E7F",
  "localized_message": "This looks like a electrical issue, so I did not send it to a plumbing business. A human dispatcher has been notified with ticket HUM-DF824E7F.",
  "ranked_providers": [],
  "provider_attempts": [],
  "memory_hits": [],
  "audit_events": [
    {
      "direction": "route",
      "category": "electrical",
      "confidence": 0.8500000000000001,
      "reason": "Detected electrical keywords."
    },
    {
      "direction": "request",
      "protocol": "api",
      "envelope": {
        "protocol": "api",
        "trace_id": "797e9d5c-8e8e-4b16-899e-e76cde7e3d04",
        "from_agent": "coordinator",
        "to_agent": "human_dispatcher",
        "handoff_type": "escalation_request",
        "payload": {
          "reason": "Unsupported category for plumbing marketplace.",
          "original_problem": "My breaker keeps tripping and the hallway outlet is dead.",
          "category": "electrical",
          "attempted_providers": []
        }
      }
    },
    {
      "direction": "response",
      "protocol": "api",
      "envelope": {
        "protocol": "api",
        "trace_id": "797e9d5c-8e8e-4b16-899e-e76cde7e3d04",
        "from_agent": "human_dispatcher",
        "to_agent": "coordinator",
        "handoff_type": "escalation_result",
        "payload": {
          "status": "human_notified",
          "ticket_id": "HUM-DF824E7F",
          "message": "Human dispatcher notified because: Unsupported category for plumbing marketplace.",
          "eta_minutes": 15
        }
      }
    }
  ]
}
```

## no_availability

### request
```json
{
  "customer_name": "Cara",
  "language": "en",
  "problem_text": "My toilet is clogged and overflowing.",
  "zipcode": "14214",
  "preferred_day": "friday",
  "preferred_time": "20:00",
  "urgency": "normal"
}
```

### response
```json
{
  "trace_id": "9886352f-80d4-4b5e-8388-92541bf39f37",
  "status": "escalated",
  "category": "plumbing",
  "provider": null,
  "scheduled_for": null,
  "human_ticket_id": "HUM-B679569E",
  "localized_message": "I could not complete the booking automatically. A human dispatcher has been notified with ticket HUM-B679569E.",
  "ranked_providers": [
    {
      "provider_id": "buffaloflow",
      "provider_name": "Buffalo Flow Plumbing",
      "protocol": "api",
      "score": 110.92,
      "rank": 1,
      "match_reasons": [
        "priority tier 1",
        "rating 4.9",
        "response 18m",
        "serves requested ZIP",
        "does not match requested window",
        "memory bonus +2.92"
      ],
      "supports_emergency": true,
      "response_minutes": 18,
      "rating": 4.9,
      "priority": 1
    },
    {
      "provider_id": "precisiondrain",
      "provider_name": "Precision Drain & Pipe",
      "protocol": "api",
      "score": 110.0,
      "rank": 2,
      "match_reasons": [
        "priority tier 3",
        "rating 4.7",
        "response 22m",
        "serves requested ZIP",
        "has slots on friday",
        "does not match requested window"
      ],
      "supports_emergency": true,
      "response_minutes": 22,
      "rating": 4.7,
      "priority": 3
    },
    {
      "provider_id": "rapidrooter",
      "provider_name": "RapidRooter",
      "protocol": "mcp",
      "score": 102.5,
      "rank": 3,
      "match_reasons": [
        "priority tier 4",
        "rating 4.8",
        "response 15m",
        "serves requested ZIP",
        "does not match requested window"
      ],
      "supports_emergency": true,
      "response_minutes": 15,
      "rating": 4.8,
      "priority": 4
    },
    {
      "provider_id": "pipepro",
      "provider_name": "PipePro Plumbing",
      "protocol": "api",
      "score": 101.0,
      "rank": 4,
      "match_reasons": [
        "priority tier 2",
        "rating 4.8",
        "response 26m",
        "serves requested ZIP",
        "does not match requested window"
      ],
      "supports_emergency": false,
      "response_minutes": 26,
      "rating": 4.8,
      "priority": 2
    },
    {
      "provider_id": "aquadoc",
      "provider_name": "AquaDoc Home Plumbing",
      "protocol": "api",
      "score": 92.0,
      "rank": 5,
      "match_reasons": [
        "priority tier 4",
        "rating 4.6",
        "response 32m",
        "serves requested ZIP",
        "does not match requested window"
      ],
      "supports_emergency": false,
      "response_minutes": 32,
      "rating": 4.6,
      "priority": 4
    },
    {
      "provider_id": "northstar",
      "provider_name": "NorthStar Plumbing",
      "protocol": "mcp",
      "score": 92.0,
      "rank": 6,
      "match_reasons": [
        "priority tier 5",
        "rating 4.6",
        "response 28m",
        "serves requested ZIP",
        "does not match requested window"
      ],
      "supports_emergency": true,
      "response_minutes": 28,
      "rating": 4.6,
      "priority": 5
    },
    {
      "provider_id": "clogbusters",
      "provider_name": "ClogBusters Co.",
      "protocol": "mcp",
      "score": 82.0,
      "rank": 7,
      "match_reasons": [
        "priority tier 6",
        "rating 4.4",
        "response 40m",
        "serves requested ZIP",
        "does not match requested window"
      ],
      "supports_emergency": false,
      "response_minutes": 40,
      "rating": 4.4,
      "priority": 6
    },
    {
      "provider_id": "lakesidepipes",
      "provider_name": "Lakeside Pipes",
      "protocol": "api",
      "score": 81.0,
      "rank": 8,
      "match_reasons": [
        "priority tier 8",
        "rating 4.2",
        "response 50m",
        "serves requested ZIP",
        "has slots on friday",
        "does not match requested window"
      ],
      "supports_emergency": false,
      "response_minutes": 50,
      "rating": 4.2,
      "priority": 8
    },
    {
      "provider_id": "drainhero",
      "provider_name": "DrainHero Services",
      "protocol": "api",
      "score": 78.0,
      "rank": 9,
      "match_reasons": [
        "priority tier 7",
        "rating 4.3",
        "response 42m",
        "serves requested ZIP",
        "does not match requested window"
      ],
      "supports_emergency": false,
      "response_minutes": 42,
      "rating": 4.3,
      "priority": 7
    }
  ],
  "provider_attempts": [
    {
      "provider_id": "buffaloflow",
      "provider_name": "Buffalo Flow Plumbing",
      "protocol": "api",
      "score": 110.92,
      "rank": 1,
      "status": "no_availability",
      "scheduled_for": null,
      "reason": "No matching availability for the requested service window."
    },
    {
      "provider_id": "precisiondrain",
      "provider_name": "Precision Drain & Pipe",
      "protocol": "api",
      "score": 110.0,
      "rank": 2,
      "status": "no_availability",
      "scheduled_for": null,
      "reason": "No matching availability for the requested service window."
    },
    {
      "provider_id": "rapidrooter",
      "provider_name": "RapidRooter",
      "protocol": "mcp",
      "score": 102.5,
      "rank": 3,
      "status": "no_availability",
      "scheduled_for": null,
      "reason": "No matching availability for the requested service window."
    },
    {
      "provider_id": "pipepro",
      "provider_name": "PipePro Plumbing",
      "protocol": "api",
      "score": 101.0,
      "rank": 4,
      "status": "no_availability",
      "scheduled_for": null,
      "reason": "No matching availability for the requested service window."
    },
    {
      "provider_id": "aquadoc",
      "provider_name": "AquaDoc Home Plumbing",
      "protocol": "api",
      "score": 92.0,
      "rank": 5,
      "status": "no_availability",
      "scheduled_for": null,
      "reason": "No matching availability for the requested service window."
    },
    {
      "provider_id": "northstar",
      "provider_name": "NorthStar Plumbing",
      "protocol": "mcp",
      "score": 92.0,
      "rank": 6,
      "status": "no_availability",
      "scheduled_for": null,
      "reason": "No matching availability for the requested service window."
    },
    {
      "provider_id": "clogbusters",
      "provider_name": "ClogBusters Co.",
      "protocol": "mcp",
      "score": 82.0,
      "rank": 7,
      "status": "no_availability",
      "scheduled_for": null,
      "reason": "No matching availability for the requested service window."
    },
    {
      "provider_id": "lakesidepipes",
      "provider_name": "Lakeside Pipes",
      "protocol": "api",
      "score": 81.0,
      "rank": 8,
      "status": "no_availability",
      "scheduled_for": null,
      "reason": "No matching availability for the requested service window."
    },
    {
      "provider_id": "drainhero",
      "provider_name": "DrainHero Services",
      "protocol": "api",
      "score": 78.0,
      "rank": 9,
      "status": "no_availability",
      "scheduled_for": null,
      "reason": "No matching availability for the requested service window."
    }
  ],
  "memory_hits": [
    {
      "memory_id": "d62eb8ee-fd72-49c5-a259-71e131d74381",
      "kind": "case",
      "score": 0.3651,
      "summary": "Booked Buffalo Flow Plumbing for a JobCategory.PLUMBING issue in ZIP 14214 at monday 09:00.",
      "status": "booked",
      "provider_id": "buffaloflow",
      "zipcode": "14214",
      "category": "plumbing"
    }
  ],
  "audit_events": [
    {
      "direction": "route",
      "category": "plumbing",
      "confidence": 0.8500000000000001,
      "reason": "Detected plumbing keywords."
    },
    {
      "direction": "memory_lookup",
      "engine": "local_vector",
      "hit_count": 1,
      "hits": [
        {
          "memory_id": "d62eb8ee-fd72-49c5-a259-71e131d74381",
          "kind": "case",
          "score": 0.3651,
          "summary": "Booked Buffalo Flow Plumbing for a JobCategory.PLUMBING issue in ZIP 14214 at monday 09:00.",
          "status": "booked",
          "provider_id": "buffaloflow",
          "zipcode": "14214",
          "category": "plumbing"
        }
      ]
    },
    {
      "direction": "ranking",
      "strategy": "parallel_fanout_with_scoring_and_memory",
      "candidate_count": 9,
      "ranked_candidates": [
        {
          "provider_id": "buffaloflow",
          "provider_name": "Buffalo Flow Plumbing",
          "protocol": "api",
          "score": 110.92,
          "match_reasons": [
            "priority tier 1",
            "rating 4.9",
            "response 18m",
            "serves requested ZIP",
            "does not match requested window",
            "memory bonus +2.92"
          ],
          "supports_emergency": true,
          "response_minutes": 18,
          "rating": 4.9,
          "priority": 1,
          "rank": 1
        },
        {
          "provider_id": "precisiondrain",
          "provider_name": "Precision Drain & Pipe",
          "protocol": "api",
          "score": 110.0,
          "match_reasons": [
            "priority tier 3",
            "rating 4.7",
            "response 22m",
            "serves requested ZIP",
            "has slots on friday",
            "does not match requested window"
          ],
          "supports_emergency": true,
          "response_minutes": 22,
          "rating": 4.7,
          "priority": 3,
          "rank": 2
        },
        {
          "provider_id": "rapidrooter",
          "provider_name": "RapidRooter",
          "protocol": "mcp",
          "score": 102.5,
          "match_reasons": [
            "priority tier 4",
            "rating 4.8",
            "response 15m",
            "serves requested ZIP",
            "does not match requested window"
          ],
          "supports_emergency": true,
          "response_minutes": 15,
          "rating": 4.8,
          "priority": 4,
          "rank": 3
        },
        {
          "provider_id": "pipepro",
          "provider_name": "PipePro Plumbing",
          "protocol": "api",
          "score": 101.0,
          "match_reasons": [
            "priority tier 2",
            "rating 4.8",
            "response 26m",
            "serves requested ZIP",
            "does not match requested window"
          ],
          "supports_emergency": false,
          "response_minutes": 26,
          "rating": 4.8,
          "priority": 2,
          "rank": 4
        },
        {
          "provider_id": "aquadoc",
          "provider_name": "AquaDoc Home Plumbing",
          "protocol": "api",
          "score": 92.0,
          "match_reasons": [
            "priority tier 4",
            "rating 4.6",
            "response 32m",
            "serves requested ZIP",
            "does not match requested window"
          ],
          "supports_emergency": false,
          "response_minutes": 32,
          "rating": 4.6,
          "priority": 4,
          "rank": 5
        },
        {
          "provider_id": "northstar",
          "provider_name": "NorthStar Plumbing",
          "protocol": "mcp",
          "score": 92.0,
          "match_reasons": [
            "priority tier 5",
            "rating 4.6",
            "response 28m",
            "serves requested ZIP",
            "does not match requested window"
          ],
          "supports_emergency": true,
          "response_minutes": 28,
          "rating": 4.6,
          "priority": 5,
          "rank": 6
        },
        {
          "provider_id": "clogbusters",
          "provider_name": "ClogBusters Co.",
          "protocol": "mcp",
          "score": 82.0,
          "match_reasons": [
            "priority tier 6",
            "rating 4.4",
            "response 40m",
            "serves requested ZIP",
            "does not match requested window"
          ],
          "supports_emergency": false,
          "response_minutes": 40,
          "rating": 4.4,
          "priority": 6,
          "rank": 7
        },
        {
          "provider_id": "lakesidepipes",
          "provider_name": "Lakeside Pipes",
          "protocol": "api",
          "score": 81.0,
          "match_reasons": [
            "priority tier 8",
            "rating 4.2",
            "response 50m",
            "serves requested ZIP",
            "has slots on friday",
            "does not match requested window"
          ],
          "supports_emergency": false,
          "response_minutes": 50,
          "rating": 4.2,
          "priority": 8,
          "rank": 8
        },
        {
          "provider_id": "drainhero",
          "provider_name": "DrainHero Services",
          "protocol": "api",
          "score": 78.0,
          "match_reasons": [
            "priority tier 7",
            "rating 4.3",
            "response 42m",
            "serves requested ZIP",
            "does not match requested window"
          ],
          "supports_emergency": false,
          "response_minutes": 42,
          "rating": 4.3,
          "priority": 7,
          "rank": 9
        }
      ]
    },
    {
      "direction": "request",
      "envelope": {
        "protocol": "mcp",
        "trace_id": "9886352f-80d4-4b5e-8388-92541bf39f37",
        "from_agent": "coordinator",
        "to_agent": "rapidrooter",
        "handoff_type": "book_job_request",
        "payload": {
          "customer_name": "Cara",
          "problem_summary": "my toilet is clogged and overflowing.",
          "zipcode": "14214",
          "preferred_day": "friday",
          "preferred_time": "20:00",
          "urgency": "normal"
        }
      },
      "protocol": "mcp",
      "latency_hint_ms": 150
    },
    {
      "direction": "response",
      "envelope": {
        "protocol": "mcp",
        "trace_id": "9886352f-80d4-4b5e-8388-92541bf39f37",
        "from_agent": "rapidrooter",
        "to_agent": "coordinator",
        "handoff_type": "book_job_result",
        "payload": {
          "status": "no_availability",
          "provider_id": "rapidrooter",
          "provider_name": "RapidRooter",
          "scheduled_for": null,
          "reason": "No matching availability for the requested service window."
        }
      },
      "protocol": "mcp",
      "latency_hint_ms": 150
    },
    {
      "direction": "request",
      "protocol": "api",
      "latency_hint_ms": 180,
      "envelope": {
        "protocol": "api",
        "trace_id": "9886352f-80d4-4b5e-8388-92541bf39f37",
        "from_agent": "coordinator",
        "to_agent": "buffaloflow",
        "handoff_type": "book_job_request",
        "payload": {
          "customer_name": "Cara",
          "problem_summary": "my toilet is clogged and overflowing.",
          "zipcode": "14214",
          "preferred_day": "friday",
          "preferred_time": "20:00",
          "urgency": "normal"
        }
      }
    },
    {
      "direction": "response",
      "protocol": "api",
      "latency_hint_ms": 180,
      "envelope": {
        "protocol": "api",
        "trace_id": "9886352f-80d4-4b5e-8388-92541bf39f37",
        "from_agent": "buffaloflow",
        "to_agent": "coordinator",
        "handoff_type": "book_job_result",
        "payload": {
          "status": "no_availability",
          "provider_id": "buffaloflow",
          "provider_name": "Buffalo Flow Plumbing",
          "scheduled_for": null,
          "reason": "No matching availability for the requested service window."
        }
      }
    },
    {
      "direction": "request",
      "protocol": "api",
      "latency_hint_ms": 220,
      "envelope": {
        "protocol": "api",
        "trace_id": "9886352f-80d4-4b5e-8388-92541bf39f37",
        "from_agent": "coordinator",
        "to_agent": "precisiondrain",
        "handoff_type": "book_job_request",
        "payload": {
          "customer_name": "Cara",
          "problem_summary": "my toilet is clogged and overflowing.",
          "zipcode": "14214",
          "preferred_day": "friday",
          "preferred_time": "20:00",
          "urgency": "normal"
        }
      }
    },
    {
      "direction": "response",
      "protocol": "api",
      "latency_hint_ms": 220,
      "envelope": {
        "protocol": "api",
        "trace_id": "9886352f-80d4-4b5e-8388-92541bf39f37",
        "from_agent": "precisiondrain",
        "to_agent": "coordinator",
        "handoff_type": "book_job_result",
        "payload": {
          "status": "no_availability",
          "provider_id": "precisiondrain",
          "provider_name": "Precision Drain & Pipe",
          "scheduled_for": null,
          "reason": "No matching availability for the requested service window."
        }
      }
    },
    {
      "direction": "request",
      "protocol": "api",
      "latency_hint_ms": 260,
      "envelope": {
        "protocol": "api",
        "trace_id": "9886352f-80d4-4b5e-8388-92541bf39f37",
        "from_agent": "coordinator",
        "to_agent": "pipepro",
        "handoff_type": "book_job_request",
        "payload": {
          "customer_name": "Cara",
          "problem_summary": "my toilet is clogged and overflowing.",
          "zipcode": "14214",
          "preferred_day": "friday",
          "preferred_time": "20:00",
          "urgency": "normal"
        }
      }
    },
    {
      "direction": "response",
      "protocol": "api",
      "latency_hint_ms": 260,
      "envelope": {
        "protocol": "api",
        "trace_id": "9886352f-80d4-4b5e-8388-92541bf39f37",
        "from_agent": "pipepro",
        "to_agent": "coordinator",
        "handoff_type": "book_job_result",
        "payload": {
          "status": "no_availability",
          "provider_id": "pipepro",
          "provider_name": "PipePro Plumbing",
          "scheduled_for": null,
          "reason": "No matching availability for the requested service window."
        }
      }
    },
    {
      "direction": "request",
      "envelope": {
        "protocol": "mcp",
        "trace_id": "9886352f-80d4-4b5e-8388-92541bf39f37",
        "from_agent": "coordinator",
        "to_agent": "northstar",
        "handoff_type": "book_job_request",
        "payload": {
          "customer_name": "Cara",
          "problem_summary": "my toilet is clogged and overflowing.",
          "zipcode": "14214",
          "preferred_day": "friday",
          "preferred_time": "20:00",
          "urgency": "normal"
        }
      },
      "protocol": "mcp",
      "latency_hint_ms": 280
    },
    {
      "direction": "response",
      "envelope": {
        "protocol": "mcp",
        "trace_id": "9886352f-80d4-4b5e-8388-92541bf39f37",
        "from_agent": "northstar",
        "to_agent": "coordinator",
        "handoff_type": "book_job_result",
        "payload": {
          "status": "no_availability",
          "provider_id": "northstar",
          "provider_name": "NorthStar Plumbing",
          "scheduled_for": null,
          "reason": "No matching availability for the requested service window."
        }
      },
      "protocol": "mcp",
      "latency_hint_ms": 280
    },
    {
      "direction": "request",
      "protocol": "api",
      "latency_hint_ms": 320,
      "envelope": {
        "protocol": "api",
        "trace_id": "9886352f-80d4-4b5e-8388-92541bf39f37",
        "from_agent": "coordinator",
        "to_agent": "aquadoc",
        "handoff_type": "book_job_request",
        "payload": {
          "customer_name": "Cara",
          "problem_summary": "my toilet is clogged and overflowing.",
          "zipcode": "14214",
          "preferred_day": "friday",
          "preferred_time": "20:00",
          "urgency": "normal"
        }
      }
    },
    {
      "direction": "response",
      "protocol": "api",
      "latency_hint_ms": 320,
      "envelope": {
        "protocol": "api",
        "trace_id": "9886352f-80d4-4b5e-8388-92541bf39f37",
        "from_agent": "aquadoc",
        "to_agent": "coordinator",
        "handoff_type": "book_job_result",
        "payload": {
          "status": "no_availability",
          "provider_id": "aquadoc",
          "provider_name": "AquaDoc Home Plumbing",
          "scheduled_for": null,
          "reason": "No matching availability for the requested service window."
        }
      }
    },
    {
      "direction": "request",
      "envelope": {
        "protocol": "mcp",
        "trace_id": "9886352f-80d4-4b5e-8388-92541bf39f37",
        "from_agent": "coordinator",
        "to_agent": "clogbusters",
        "handoff_type": "book_job_request",
        "payload": {
          "customer_name": "Cara",
          "problem_summary": "my toilet is clogged and overflowing.",
          "zipcode": "14214",
          "preferred_day": "friday",
          "preferred_time": "20:00",
          "urgency": "normal"
        }
      },
      "protocol": "mcp",
      "latency_hint_ms": 400
    },
    {
      "direction": "response",
      "envelope": {
        "protocol": "mcp",
        "trace_id": "9886352f-80d4-4b5e-8388-92541bf39f37",
        "from_agent": "clogbusters",
        "to_agent": "coordinator",
        "handoff_type": "book_job_result",
        "payload": {
          "status": "no_availability",
          "provider_id": "clogbusters",
          "provider_name": "ClogBusters Co.",
          "scheduled_for": null,
          "reason": "No matching availability for the requested service window."
        }
      },
      "protocol": "mcp",
      "latency_hint_ms": 400
    },
    {
      "direction": "request",
      "protocol": "api",
      "latency_hint_ms": 420,
      "envelope": {
        "protocol": "api",
        "trace_id": "9886352f-80d4-4b5e-8388-92541bf39f37",
        "from_agent": "coordinator",
        "to_agent": "drainhero",
        "handoff_type": "book_job_request",
        "payload": {
          "customer_name": "Cara",
          "problem_summary": "my toilet is clogged and overflowing.",
          "zipcode": "14214",
          "preferred_day": "friday",
          "preferred_time": "20:00",
          "urgency": "normal"
        }
      }
    },
    {
      "direction": "response",
      "protocol": "api",
      "latency_hint_ms": 420,
      "envelope": {
        "protocol": "api",
        "trace_id": "9886352f-80d4-4b5e-8388-92541bf39f37",
        "from_agent": "drainhero",
        "to_agent": "coordinator",
        "handoff_type": "book_job_result",
        "payload": {
          "status": "no_availability",
          "provider_id": "drainhero",
          "provider_name": "DrainHero Services",
          "scheduled_for": null,
          "reason": "No matching availability for the requested service window."
        }
      }
    },
    {
      "direction": "request",
      "protocol": "api",
      "latency_hint_ms": 500,
      "envelope": {
        "protocol": "api",
        "trace_id": "9886352f-80d4-4b5e-8388-92541bf39f37",
        "from_agent": "coordinator",
        "to_agent": "lakesidepipes",
        "handoff_type": "book_job_request",
        "payload": {
          "customer_name": "Cara",
          "problem_summary": "my toilet is clogged and overflowing.",
          "zipcode": "14214",
          "preferred_day": "friday",
          "preferred_time": "20:00",
          "urgency": "normal"
        }
      }
    },
    {
      "direction": "response",
      "protocol": "api",
      "latency_hint_ms": 500,
      "envelope": {
        "protocol": "api",
        "trace_id": "9886352f-80d4-4b5e-8388-92541bf39f37",
        "from_agent": "lakesidepipes",
        "to_agent": "coordinator",
        "handoff_type": "book_job_result",
        "payload": {
          "status": "no_availability",
          "provider_id": "lakesidepipes",
          "provider_name": "Lakeside Pipes",
          "scheduled_for": null,
          "reason": "No matching availability for the requested service window."
        }
      }
    },
    {
      "direction": "parallel_dispatch",
      "provider_count": 9,
      "results": [
        {
          "provider_id": "buffaloflow",
          "provider_name": "Buffalo Flow Plumbing",
          "protocol": "api",
          "score": 110.92,
          "rank": 1,
          "status": "no_availability",
          "scheduled_for": null,
          "reason": "No matching availability for the requested service window."
        },
        {
          "provider_id": "precisiondrain",
          "provider_name": "Precision Drain & Pipe",
          "protocol": "api",
          "score": 110.0,
          "rank": 2,
          "status": "no_availability",
          "scheduled_for": null,
          "reason": "No matching availability for the requested service window."
        },
        {
          "provider_id": "rapidrooter",
          "provider_name": "RapidRooter",
          "protocol": "mcp",
          "score": 102.5,
          "rank": 3,
          "status": "no_availability",
          "scheduled_for": null,
          "reason": "No matching availability for the requested service window."
        },
        {
          "provider_id": "pipepro",
          "provider_name": "PipePro Plumbing",
          "protocol": "api",
          "score": 101.0,
          "rank": 4,
          "status": "no_availability",
          "scheduled_for": null,
          "reason": "No matching availability for the requested service window."
        },
        {
          "provider_id": "aquadoc",
          "provider_name": "AquaDoc Home Plumbing",
          "protocol": "api",
          "score": 92.0,
          "rank": 5,
          "status": "no_availability",
          "scheduled_for": null,
          "reason": "No matching availability for the requested service window."
        },
        {
          "provider_id": "northstar",
          "provider_name": "NorthStar Plumbing",
          "protocol": "mcp",
          "score": 92.0,
          "rank": 6,
          "status": "no_availability",
          "scheduled_for": null,
          "reason": "No matching availability for the requested service window."
        },
        {
          "provider_id": "clogbusters",
          "provider_name": "ClogBusters Co.",
          "protocol": "mcp",
          "score": 82.0,
          "rank": 7,
          "status": "no_availability",
          "scheduled_for": null,
          "reason": "No matching availability for the requested service window."
        },
        {
          "provider_id": "lakesidepipes",
          "provider_name": "Lakeside Pipes",
          "protocol": "api",
          "score": 81.0,
          "rank": 8,
          "status": "no_availability",
          "scheduled_for": null,
          "reason": "No matching availability for the requested service window."
        },
        {
          "provider_id": "drainhero",
          "provider_name": "DrainHero Services",
          "protocol": "api",
          "score": 78.0,
          "rank": 9,
          "status": "no_availability",
          "scheduled_for": null,
          "reason": "No matching availability for the requested service window."
        }
      ]
    },
    {
      "direction": "request",
      "protocol": "api",
      "envelope": {
        "protocol": "api",
        "trace_id": "9886352f-80d4-4b5e-8388-92541bf39f37",
        "from_agent": "coordinator",
        "to_agent": "human_dispatcher",
        "handoff_type": "escalation_request",
        "payload": {
          "reason": "All matching plumbing businesses reported no availability.",
          "original_problem": "My toilet is clogged and overflowing.",
          "category": "plumbing",
          "attempted_providers": [
            "buffaloflow",
            "precisiondrain",
            "rapidrooter",
            "pipepro",
            "aquadoc",
            "northstar",
            "clogbusters",
            "lakesidepipes",
            "drainhero"
          ]
        }
      }
    },
    {
      "direction": "response",
      "protocol": "api",
      "envelope": {
        "protocol": "api",
        "trace_id": "9886352f-80d4-4b5e-8388-92541bf39f37",
        "from_agent": "human_dispatcher",
        "to_agent": "coordinator",
        "handoff_type": "escalation_result",
        "payload": {
          "status": "human_notified",
          "ticket_id": "HUM-B679569E",
          "message": "Human dispatcher notified because: All matching plumbing businesses reported no availability.",
          "eta_minutes": 15
        }
      }
    }
  ]
}
```

## human_escalation

### request
```json
{
  "customer_name": "Dev",
  "language": "en",
  "problem_text": "Something is wrong at home and I need help.",
  "zipcode": "14214",
  "urgency": "normal"
}
```

### response
```json
{
  "trace_id": "b4fc81e0-2ec1-451d-8fe8-3bf9ce30ff29",
  "status": "escalated",
  "category": "unknown",
  "provider": null,
  "scheduled_for": null,
  "human_ticket_id": "HUM-474D1DF2",
  "localized_message": "This looks like a unknown issue, so I did not send it to a plumbing business. A human dispatcher has been notified with ticket HUM-474D1DF2.",
  "ranked_providers": [],
  "provider_attempts": [],
  "memory_hits": [],
  "audit_events": [
    {
      "direction": "route",
      "category": "unknown",
      "confidence": 0.3,
      "reason": "Not enough domain-specific evidence."
    },
    {
      "direction": "request",
      "protocol": "api",
      "envelope": {
        "protocol": "api",
        "trace_id": "b4fc81e0-2ec1-451d-8fe8-3bf9ce30ff29",
        "from_agent": "coordinator",
        "to_agent": "human_dispatcher",
        "handoff_type": "escalation_request",
        "payload": {
          "reason": "Unsupported category for plumbing marketplace.",
          "original_problem": "Something is wrong at home and I need help.",
          "category": "unknown",
          "attempted_providers": []
        }
      }
    },
    {
      "direction": "response",
      "protocol": "api",
      "envelope": {
        "protocol": "api",
        "trace_id": "b4fc81e0-2ec1-451d-8fe8-3bf9ce30ff29",
        "from_agent": "human_dispatcher",
        "to_agent": "coordinator",
        "handoff_type": "escalation_result",
        "payload": {
          "status": "human_notified",
          "ticket_id": "HUM-474D1DF2",
          "message": "Human dispatcher notified because: Unsupported category for plumbing marketplace.",
          "eta_minutes": 15
        }
      }
    }
  ]
}
```

## bonus_emergency_mcp_spanish

### request
```json
{
  "customer_name": "Elena",
  "language": "es",
  "problem_text": "Tengo una fuga en la tuberia del baño y necesito ayuda urgente.",
  "zipcode": "60601",
  "urgency": "emergency"
}
```

### response
```json
{
  "trace_id": "9279a434-947a-4990-9bc5-ed444719f836",
  "status": "booked",
  "category": "plumbing",
  "provider": "RapidRooter",
  "scheduled_for": "today 18:00",
  "human_ticket_id": null,
  "localized_message": "Reservado con RapidRooter para today 18:00.",
  "ranked_providers": [
    {
      "provider_id": "rapidrooter",
      "provider_name": "RapidRooter",
      "protocol": "mcp",
      "score": 172.5,
      "rank": 1,
      "match_reasons": [
        "priority tier 4",
        "rating 4.8",
        "response 15m",
        "serves requested ZIP",
        "matches requested service window",
        "supports emergency dispatch"
      ],
      "supports_emergency": true,
      "response_minutes": 15,
      "rating": 4.8,
      "priority": 4
    },
    {
      "provider_id": "precisiondrain",
      "provider_name": "Precision Drain & Pipe",
      "protocol": "api",
      "score": 170.0,
      "rank": 2,
      "match_reasons": [
        "priority tier 3",
        "rating 4.7",
        "response 22m",
        "serves requested ZIP",
        "matches requested service window",
        "supports emergency dispatch"
      ],
      "supports_emergency": true,
      "response_minutes": 22,
      "rating": 4.7,
      "priority": 3
    },
    {
      "provider_id": "northstar",
      "provider_name": "NorthStar Plumbing",
      "protocol": "mcp",
      "score": 162.0,
      "rank": 3,
      "match_reasons": [
        "priority tier 5",
        "rating 4.6",
        "response 28m",
        "serves requested ZIP",
        "matches requested service window",
        "supports emergency dispatch"
      ],
      "supports_emergency": true,
      "response_minutes": 28,
      "rating": 4.6,
      "priority": 5
    }
  ],
  "provider_attempts": [
    {
      "provider_id": "rapidrooter",
      "provider_name": "RapidRooter",
      "protocol": "mcp",
      "score": 172.5,
      "rank": 1,
      "status": "booked",
      "scheduled_for": "today 18:00",
      "reason": "Tentative slot held for final coordinator confirmation."
    },
    {
      "provider_id": "precisiondrain",
      "provider_name": "Precision Drain & Pipe",
      "protocol": "api",
      "score": 170.0,
      "rank": 2,
      "status": "booked",
      "scheduled_for": "today 15:00",
      "reason": "Tentative slot held for final coordinator confirmation."
    },
    {
      "provider_id": "northstar",
      "provider_name": "NorthStar Plumbing",
      "protocol": "mcp",
      "score": 162.0,
      "rank": 3,
      "status": "booked",
      "scheduled_for": "today 16:30",
      "reason": "Tentative slot held for final coordinator confirmation."
    }
  ],
  "memory_hits": [],
  "audit_events": [
    {
      "direction": "route",
      "category": "plumbing",
      "confidence": 0.8500000000000001,
      "reason": "Detected plumbing keywords."
    },
    {
      "direction": "memory_lookup",
      "engine": "local_vector",
      "hit_count": 0,
      "hits": []
    },
    {
      "direction": "ranking",
      "strategy": "parallel_fanout_with_scoring_and_memory",
      "candidate_count": 3,
      "ranked_candidates": [
        {
          "provider_id": "rapidrooter",
          "provider_name": "RapidRooter",
          "protocol": "mcp",
          "score": 172.5,
          "match_reasons": [
            "priority tier 4",
            "rating 4.8",
            "response 15m",
            "serves requested ZIP",
            "matches requested service window",
            "supports emergency dispatch"
          ],
          "supports_emergency": true,
          "response_minutes": 15,
          "rating": 4.8,
          "priority": 4,
          "rank": 1
        },
        {
          "provider_id": "precisiondrain",
          "provider_name": "Precision Drain & Pipe",
          "protocol": "api",
          "score": 170.0,
          "match_reasons": [
            "priority tier 3",
            "rating 4.7",
            "response 22m",
            "serves requested ZIP",
            "matches requested service window",
            "supports emergency dispatch"
          ],
          "supports_emergency": true,
          "response_minutes": 22,
          "rating": 4.7,
          "priority": 3,
          "rank": 2
        },
        {
          "provider_id": "northstar",
          "provider_name": "NorthStar Plumbing",
          "protocol": "mcp",
          "score": 162.0,
          "match_reasons": [
            "priority tier 5",
            "rating 4.6",
            "response 28m",
            "serves requested ZIP",
            "matches requested service window",
            "supports emergency dispatch"
          ],
          "supports_emergency": true,
          "response_minutes": 28,
          "rating": 4.6,
          "priority": 5,
          "rank": 3
        }
      ]
    },
    {
      "direction": "request",
      "envelope": {
        "protocol": "mcp",
        "trace_id": "9279a434-947a-4990-9bc5-ed444719f836",
        "from_agent": "coordinator",
        "to_agent": "rapidrooter",
        "handoff_type": "book_job_request",
        "payload": {
          "customer_name": "Elena",
          "problem_summary": "tengo una leak en la pipe del baño y necesito ayuda urgente.",
          "zipcode": "60601",
          "preferred_day": null,
          "preferred_time": null,
          "urgency": "emergency"
        }
      },
      "protocol": "mcp",
      "latency_hint_ms": 150
    },
    {
      "direction": "response",
      "envelope": {
        "protocol": "mcp",
        "trace_id": "9279a434-947a-4990-9bc5-ed444719f836",
        "from_agent": "rapidrooter",
        "to_agent": "coordinator",
        "handoff_type": "book_job_result",
        "payload": {
          "status": "booked",
          "provider_id": "rapidrooter",
          "provider_name": "RapidRooter",
          "scheduled_for": "today 18:00",
          "reason": "Tentative slot held for final coordinator confirmation."
        }
      },
      "protocol": "mcp",
      "latency_hint_ms": 150
    },
    {
      "direction": "request",
      "protocol": "api",
      "latency_hint_ms": 220,
      "envelope": {
        "protocol": "api",
        "trace_id": "9279a434-947a-4990-9bc5-ed444719f836",
        "from_agent": "coordinator",
        "to_agent": "precisiondrain",
        "handoff_type": "book_job_request",
        "payload": {
          "customer_name": "Elena",
          "problem_summary": "tengo una leak en la pipe del baño y necesito ayuda urgente.",
          "zipcode": "60601",
          "preferred_day": null,
          "preferred_time": null,
          "urgency": "emergency"
        }
      }
    },
    {
      "direction": "response",
      "protocol": "api",
      "latency_hint_ms": 220,
      "envelope": {
        "protocol": "api",
        "trace_id": "9279a434-947a-4990-9bc5-ed444719f836",
        "from_agent": "precisiondrain",
        "to_agent": "coordinator",
        "handoff_type": "book_job_result",
        "payload": {
          "status": "booked",
          "provider_id": "precisiondrain",
          "provider_name": "Precision Drain & Pipe",
          "scheduled_for": "today 15:00",
          "reason": "Tentative slot held for final coordinator confirmation."
        }
      }
    },
    {
      "direction": "request",
      "envelope": {
        "protocol": "mcp",
        "trace_id": "9279a434-947a-4990-9bc5-ed444719f836",
        "from_agent": "coordinator",
        "to_agent": "northstar",
        "handoff_type": "book_job_request",
        "payload": {
          "customer_name": "Elena",
          "problem_summary": "tengo una leak en la pipe del baño y necesito ayuda urgente.",
          "zipcode": "60601",
          "preferred_day": null,
          "preferred_time": null,
          "urgency": "emergency"
        }
      },
      "protocol": "mcp",
      "latency_hint_ms": 280
    },
    {
      "direction": "response",
      "envelope": {
        "protocol": "mcp",
        "trace_id": "9279a434-947a-4990-9bc5-ed444719f836",
        "from_agent": "northstar",
        "to_agent": "coordinator",
        "handoff_type": "book_job_result",
        "payload": {
          "status": "booked",
          "provider_id": "northstar",
          "provider_name": "NorthStar Plumbing",
          "scheduled_for": "today 16:30",
          "reason": "Tentative slot held for final coordinator confirmation."
        }
      },
      "protocol": "mcp",
      "latency_hint_ms": 280
    },
    {
      "direction": "parallel_dispatch",
      "provider_count": 3,
      "results": [
        {
          "provider_id": "rapidrooter",
          "provider_name": "RapidRooter",
          "protocol": "mcp",
          "score": 172.5,
          "rank": 1,
          "status": "booked",
          "scheduled_for": "today 18:00",
          "reason": "Tentative slot held for final coordinator confirmation."
        },
        {
          "provider_id": "precisiondrain",
          "provider_name": "Precision Drain & Pipe",
          "protocol": "api",
          "score": 170.0,
          "rank": 2,
          "status": "booked",
          "scheduled_for": "today 15:00",
          "reason": "Tentative slot held for final coordinator confirmation."
        },
        {
          "provider_id": "northstar",
          "provider_name": "NorthStar Plumbing",
          "protocol": "mcp",
          "score": 162.0,
          "rank": 3,
          "status": "booked",
          "scheduled_for": "today 16:30",
          "reason": "Tentative slot held for final coordinator confirmation."
        }
      ]
    }
  ]
}
```
