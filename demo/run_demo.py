from __future__ import annotations

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from fastapi.testclient import TestClient
from agent_marketplace.app import create_app

SCENARIOS = [
    (
        "happy_path",
        {
            "customer_name": "Ava",
            "language": "en",
            "problem_text": "There is a leak under my kitchen sink.",
            "zipcode": "14214",
            "preferred_day": "monday",
            "preferred_time": "09:00",
            "urgency": "normal",
        },
    ),
    (
        "wrong_category",
        {
            "customer_name": "Ben",
            "language": "en",
            "problem_text": "My breaker keeps tripping and the hallway outlet is dead.",
            "zipcode": "14214",
            "urgency": "normal",
        },
    ),
    (
        "no_availability",
        {
            "customer_name": "Cara",
            "language": "en",
            "problem_text": "My toilet is clogged and overflowing.",
            "zipcode": "14214",
            "preferred_day": "friday",
            "preferred_time": "20:00",
            "urgency": "normal",
        },
    ),
    (
        "human_escalation",
        {
            "customer_name": "Dev",
            "language": "en",
            "problem_text": "Something is wrong at home and I need help.",
            "zipcode": "14214",
            "urgency": "normal",
        },
    ),
    (
        "bonus_emergency_mcp_spanish",
        {
            "customer_name": "Elena",
            "language": "es",
            "problem_text": "Tengo una fuga en la tuberia del baño y necesito ayuda urgente.",
            "zipcode": "60601",
            "urgency": "emergency",
        },
    ),
]

def main() -> None:
    client = TestClient(create_app())
    lines: list[str] = [
        "# Demo transcripts",
        "",
        "These transcripts show the five assignment scenarios running against the local app.",
        "",
    ]

    for name, payload in SCENARIOS:
        response = client.post("/marketplace/submit", json=payload)
        body = response.json()
        lines.append(f"## {name}")
        lines.append("")
        lines.append("### request")
        lines.append("```json")
        lines.append(json.dumps(payload, indent=2, ensure_ascii=False))
        lines.append("```")
        lines.append("")
        lines.append("### response")
        lines.append("```json")
        lines.append(json.dumps(body, indent=2, ensure_ascii=False))
        lines.append("```")
        lines.append("")

    output_path = ROOT / "demo" / "transcripts.md"
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text("\n".join(lines), encoding="utf-8")
    print(f"Wrote transcripts to {output_path}")

if __name__ == "__main__":
    main()