from __future__ import annotations

import threading
from collections import Counter
from statistics import mean


class MetricsStore:
    def __init__(self) -> None:
        self._lock = threading.Lock()
        self.request_count = 0
        self.request_status = Counter()
        self.category_count = Counter()
        self.provider_wins = Counter()
        self.protocol_count = Counter()
        self.rate_limit_rejections = 0
        self.auth_failures = 0
        self.request_latencies_ms: list[float] = []
        self.provider_attempt_count = 0
        self.escalation_count = 0
        self.memory_reads = 0
        self.memory_writes = 0

    def record_request(self, *, status: str, category: str, latency_ms: float, provider: str | None = None, escalated: bool = False) -> None:
        with self._lock:
            self.request_count += 1
            self.request_status[status] += 1
            self.category_count[category] += 1
            self.request_latencies_ms.append(round(latency_ms, 2))
            if provider:
                self.provider_wins[provider] += 1
            if escalated:
                self.escalation_count += 1

    def record_protocol(self, protocol: str) -> None:
        with self._lock:
            self.protocol_count[protocol] += 1

    def record_provider_attempts(self, count: int) -> None:
        with self._lock:
            self.provider_attempt_count += count

    def record_rate_limit_rejection(self) -> None:
        with self._lock:
            self.rate_limit_rejections += 1

    def record_auth_failure(self) -> None:
        with self._lock:
            self.auth_failures += 1

    def record_memory_read(self, count: int) -> None:
        with self._lock:
            self.memory_reads += count

    def record_memory_write(self) -> None:
        with self._lock:
            self.memory_writes += 1

    def summary(self) -> dict:
        with self._lock:
            avg_latency = round(mean(self.request_latencies_ms), 2) if self.request_latencies_ms else 0.0
            p95_latency = 0.0
            if self.request_latencies_ms:
                ordered = sorted(self.request_latencies_ms)
                idx = max(0, min(len(ordered) - 1, int(round(0.95 * (len(ordered) - 1)))))
                p95_latency = ordered[idx]
            return {
                "request_count": self.request_count,
                "request_status": dict(self.request_status),
                "category_count": dict(self.category_count),
                "provider_wins": dict(self.provider_wins),
                "protocol_count": dict(self.protocol_count),
                "avg_latency_ms": avg_latency,
                "p95_latency_ms": p95_latency,
                "provider_attempt_count": self.provider_attempt_count,
                "escalation_count": self.escalation_count,
                "rate_limit_rejections": self.rate_limit_rejections,
                "auth_failures": self.auth_failures,
                "memory_reads": self.memory_reads,
                "memory_writes": self.memory_writes,
            }

    def prometheus_text(self) -> str:
        data = self.summary()
        lines = [
            "# HELP marketplace_requests_total Total marketplace requests",
            "# TYPE marketplace_requests_total counter",
            f"marketplace_requests_total {data['request_count']}",
            "# HELP marketplace_avg_latency_ms Average request latency in milliseconds",
            "# TYPE marketplace_avg_latency_ms gauge",
            f"marketplace_avg_latency_ms {data['avg_latency_ms']}",
            "# HELP marketplace_p95_latency_ms P95 request latency in milliseconds",
            "# TYPE marketplace_p95_latency_ms gauge",
            f"marketplace_p95_latency_ms {data['p95_latency_ms']}",
            f"marketplace_provider_attempts_total {data['provider_attempt_count']}",
            f"marketplace_escalations_total {data['escalation_count']}",
            f"marketplace_memory_reads_total {data['memory_reads']}",
            f"marketplace_memory_writes_total {data['memory_writes']}",
        ]
        for status, count in data["request_status"].items():
            lines.append(f'marketplace_request_status_total{{status="{status}"}} {count}')
        for provider, count in data["provider_wins"].items():
            lines.append(f'marketplace_provider_wins_total{{provider="{provider}"}} {count}')
        return "\n".join(lines) + "\n"
