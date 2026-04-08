from __future__ import annotations

import re
from enum import Enum
from typing import Any, Literal
from uuid import uuid4

from pydantic import BaseModel, Field, field_validator, model_validator

VALID_DAYS = {"monday", "tuesday", "wednesday", "thursday", "friday", "saturday", "sunday", "today"}
TIME_RE = re.compile(r"^(?:[01]\d|2[0-3]):[0-5]\d$")


class Protocol(str, Enum):
    API = "api"
    MCP = "mcp"


class HandoffType(str, Enum):
    ROUTE_INTENT = "route_intent"
    BOOK_JOB_REQUEST = "book_job_request"
    BOOK_JOB_RESULT = "book_job_result"
    ESCALATION_REQUEST = "escalation_request"
    ESCALATION_RESULT = "escalation_result"


class JobCategory(str, Enum):
    PLUMBING = "plumbing"
    ELECTRICAL = "electrical"
    HVAC = "hvac"
    UNKNOWN = "unknown"


class CustomerRequest(BaseModel):
    customer_name: str = Field(default="Customer", max_length=80)
    language: Literal["en", "es", "hi"] = Field(default="en")
    problem_text: str = Field(max_length=500)
    zipcode: str = Field(default="14214")
    preferred_day: str | None = None
    preferred_time: str | None = None
    urgency: Literal["normal", "emergency"] = "normal"

    @field_validator("customer_name")
    @classmethod
    def validate_customer_name(cls, value: str) -> str:
        value = value.strip()
        if len(value) < 2:
            raise ValueError("customer_name must be at least 2 characters")
        return value

    @field_validator("problem_text")
    @classmethod
    def validate_problem_text(cls, value: str) -> str:
        value = value.strip()
        if len(value) < 10:
            raise ValueError("problem_text must be at least 10 characters")
        return value

    @field_validator("zipcode")
    @classmethod
    def validate_zipcode(cls, value: str) -> str:
        value = value.strip()
        if not value.isdigit() or len(value) != 5:
            raise ValueError("zipcode must be a 5 digit ZIP code")
        return value

    @field_validator("preferred_day")
    @classmethod
    def validate_preferred_day(cls, value: str | None) -> str | None:
        if value is None or value == "":
            return None
        normalized = value.strip().lower()
        if normalized not in VALID_DAYS:
            raise ValueError("preferred_day must be a weekday name")
        return normalized

    @field_validator("preferred_time")
    @classmethod
    def validate_preferred_time(cls, value: str | None) -> str | None:
        if value is None or value == "":
            return None
        normalized = value.strip()
        if not TIME_RE.match(normalized):
            raise ValueError("preferred_time must use HH:MM 24-hour format")
        return normalized

    @model_validator(mode="after")
    def validate_day_time_pair(self) -> "CustomerRequest":
        if self.preferred_time and not self.preferred_day:
            raise ValueError("preferred_day is required when preferred_time is provided")
        return self


class RouteDecision(BaseModel):
    category: JobCategory
    confidence: float
    reason: str
    extracted_problem: str


class BookingRequest(BaseModel):
    customer_name: str
    problem_summary: str
    zipcode: str
    preferred_day: str | None = None
    preferred_time: str | None = None
    urgency: str = "normal"

    @field_validator("preferred_day")
    @classmethod
    def validate_booking_day(cls, value: str | None) -> str | None:
        if value is None or value == "":
            return None
        normalized = value.strip().lower()
        if normalized not in VALID_DAYS:
            raise ValueError("preferred_day must be a weekday name")
        return normalized

    @field_validator("preferred_time")
    @classmethod
    def validate_booking_time(cls, value: str | None) -> str | None:
        if value is None or value == "":
            return None
        normalized = value.strip()
        if not TIME_RE.match(normalized):
            raise ValueError("preferred_time must use HH:MM 24-hour format")
        return normalized


class BookingResult(BaseModel):
    status: Literal["booked", "no_availability", "rejected"]
    provider_id: str
    provider_name: str
    scheduled_for: str | None = None
    reason: str


class EscalationRequest(BaseModel):
    reason: str
    original_problem: str
    category: str
    attempted_providers: list[str] = Field(default_factory=list)


class EscalationResult(BaseModel):
    status: Literal["human_notified"]
    ticket_id: str
    message: str
    eta_minutes: int = 15


class RankedProvider(BaseModel):
    provider_id: str
    provider_name: str
    protocol: str
    score: float
    rank: int
    match_reasons: list[str] = Field(default_factory=list)
    supports_emergency: bool = False
    response_minutes: int = 0
    rating: float = 0.0
    priority: int = 100


class ProviderAttempt(BaseModel):
    provider_id: str
    provider_name: str
    protocol: str
    score: float
    rank: int
    status: Literal["booked", "no_availability", "rejected"]
    scheduled_for: str | None = None
    reason: str


class MemoryHit(BaseModel):
    memory_id: str
    kind: str
    score: float
    summary: str
    status: str
    provider_id: str | None = None
    zipcode: str | None = None
    category: str | None = None


class HandoffEnvelope(BaseModel):
    protocol: Protocol
    trace_id: str = Field(default_factory=lambda: str(uuid4()))
    from_agent: str
    to_agent: str
    handoff_type: HandoffType
    payload: dict[str, Any]


class MarketplaceResponse(BaseModel):
    trace_id: str
    status: Literal["booked", "escalated"]
    category: str
    provider: str | None = None
    scheduled_for: str | None = None
    human_ticket_id: str | None = None
    localized_message: str
    ranked_providers: list[RankedProvider] = Field(default_factory=list)
    provider_attempts: list[ProviderAttempt] = Field(default_factory=list)
    memory_hits: list[MemoryHit] = Field(default_factory=list)
    audit_events: list[dict[str, Any]] = Field(default_factory=list)
