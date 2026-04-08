from __future__ import annotations

from collections import defaultdict
from copy import deepcopy
from typing import Any


class AuditStore:
    def __init__(self) -> None:
        self._events: dict[str, list[dict[str, Any]]] = defaultdict(list)

    def append(self, trace_id: str, event: dict[str, Any]) -> None:
        self._events[trace_id].append(deepcopy(event))

    def list(self, trace_id: str) -> list[dict[str, Any]]:
        return deepcopy(self._events.get(trace_id, []))

    def reset(self) -> None:
        self._events.clear()
