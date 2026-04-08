from __future__ import annotations

import hashlib
import os
import re
import threading
import time
from collections import defaultdict, deque
from typing import Deque

from fastapi import HTTPException, Request

EMAIL_RE = re.compile(r"\b[\w.+-]+@[\w-]+\.[\w.-]+\b")
PHONE_RE = re.compile(r"(?:\+?\d[\d\-() ]{7,}\d)")
LONG_NUMBER_RE = re.compile(r"\b\d{9,}\b")


class RateLimiter:
    def __init__(self, limit: int = 60, window_seconds: int = 60) -> None:
        self.limit = limit
        self.window_seconds = window_seconds
        self._hits: dict[str, Deque[float]] = defaultdict(deque)
        self._lock = threading.Lock()

    def check(self, key: str) -> tuple[bool, int]:
        now = time.time()
        with self._lock:
            bucket = self._hits[key]
            while bucket and now - bucket[0] > self.window_seconds:
                bucket.popleft()
            if len(bucket) >= self.limit:
                retry_after = max(1, int(self.window_seconds - (now - bucket[0])))
                return False, retry_after
            bucket.append(now)
            return True, 0


def redact_pii(text: str) -> str:
    text = EMAIL_RE.sub("[redacted-email]", text)
    text = PHONE_RE.sub("[redacted-phone]", text)
    text = LONG_NUMBER_RE.sub("[redacted-number]", text)
    return text


def pseudonymize(value: str) -> str:
    digest = hashlib.sha256(value.encode("utf-8")).hexdigest()[:10]
    return f"anon-{digest}"


def get_request_identity(request: Request) -> str:
    forwarded = request.headers.get("x-forwarded-for")
    if forwarded:
        return forwarded.split(",")[0].strip()
    return request.client.host if request.client else "unknown"


def enforce_api_key(request: Request) -> None:
    configured = os.getenv("MARKETPLACE_API_KEY", "").strip()
    if not configured:
        return
    supplied = request.headers.get("x-api-key", "")
    if supplied != configured:
        raise HTTPException(status_code=401, detail="Invalid API key")


def validate_handoff_target(endpoint_target: str, envelope_target: str, endpoint_protocol: str, envelope_protocol: str) -> None:
    if endpoint_target != envelope_target:
        raise HTTPException(status_code=400, detail="Handoff target mismatch")
    if endpoint_protocol != envelope_protocol:
        raise HTTPException(status_code=400, detail="Protocol mismatch")
