from __future__ import annotations

from dataclasses import asdict, dataclass, field

from agent_marketplace.schemas import BookingRequest, Protocol


@dataclass
class ProviderProfile:
    provider_id: str
    name: str
    protocol: Protocol
    service_categories: list[str]
    zipcodes: list[str]
    priority: int = 100
    supports_emergency: bool = False
    schedule_by_day: dict[str, list[str]] = field(default_factory=dict)
    rating: float = 4.5
    response_minutes: int = 60
    service_radius_note: str = "local"

    def can_service(self, zipcode: str) -> bool:
        return zipcode in self.zipcodes

    def has_requested_slot(self, booking: BookingRequest) -> bool:
        if booking.urgency == "emergency" and self.supports_emergency:
            return bool(self.schedule_by_day.get("today", []))
        if booking.preferred_day and booking.preferred_time:
            return booking.preferred_time in self.schedule_by_day.get(booking.preferred_day.lower(), [])
        if booking.preferred_day:
            return bool(self.schedule_by_day.get(booking.preferred_day.lower(), []))
        return any(slots for day, slots in self.schedule_by_day.items() if day != "today")

    def supports_day(self, day: str | None) -> bool:
        if not day:
            return True
        return bool(self.schedule_by_day.get(day.lower(), []))

    def to_summary(self) -> dict:
        return asdict(self)


class ProviderDirectory:
    def __init__(self) -> None:
        self.providers = {
            "buffaloflow": ProviderProfile(
                provider_id="buffaloflow",
                name="Buffalo Flow Plumbing",
                protocol=Protocol.API,
                priority=1,
                rating=4.9,
                response_minutes=18,
                service_categories=["plumbing"],
                zipcodes=["14214", "14215"],
                supports_emergency=True,
                service_radius_note="Buffalo core",
                schedule_by_day={
                    "monday": ["08:00", "09:00", "12:00"],
                    "tuesday": ["09:00", "14:00"],
                    "today": ["17:00"],
                },
            ),
            "pipepro": ProviderProfile(
                provider_id="pipepro",
                name="PipePro Plumbing",
                protocol=Protocol.API,
                priority=2,
                rating=4.8,
                response_minutes=26,
                service_categories=["plumbing"],
                zipcodes=["14214", "10001"],
                supports_emergency=False,
                service_radius_note="Multi-city",
                schedule_by_day={
                    "monday": ["09:00", "13:00"],
                    "tuesday": ["10:00"],
                },
            ),
            "precisiondrain": ProviderProfile(
                provider_id="precisiondrain",
                name="Precision Drain & Pipe",
                protocol=Protocol.API,
                priority=3,
                rating=4.7,
                response_minutes=22,
                service_categories=["plumbing"],
                zipcodes=["14214", "60601"],
                supports_emergency=True,
                service_radius_note="Regional",
                schedule_by_day={
                    "monday": ["09:00", "16:00"],
                    "friday": ["17:00"],
                    "today": ["15:00"],
                },
            ),
            "rapidrooter": ProviderProfile(
                provider_id="rapidrooter",
                name="RapidRooter",
                protocol=Protocol.MCP,
                priority=4,
                rating=4.8,
                response_minutes=15,
                service_categories=["plumbing"],
                zipcodes=["14214", "60601"],
                supports_emergency=True,
                service_radius_note="Metro emergency",
                schedule_by_day={
                    "monday": ["09:00", "11:00"],
                    "tuesday": ["08:00", "15:00"],
                    "today": ["18:00"],
                },
            ),
            "aquadoc": ProviderProfile(
                provider_id="aquadoc",
                name="AquaDoc Home Plumbing",
                protocol=Protocol.API,
                priority=4,
                rating=4.6,
                response_minutes=32,
                service_categories=["plumbing"],
                zipcodes=["14214", "14604"],
                supports_emergency=False,
                service_radius_note="Upstate",
                schedule_by_day={
                    "monday": ["09:00"],
                    "tuesday": ["11:00"],
                    "thursday": ["13:00"],
                },
            ),
            "northstar": ProviderProfile(
                provider_id="northstar",
                name="NorthStar Plumbing",
                protocol=Protocol.MCP,
                priority=5,
                rating=4.6,
                response_minutes=28,
                service_categories=["plumbing"],
                zipcodes=["14214", "60601", "15213"],
                supports_emergency=True,
                service_radius_note="Great Lakes",
                schedule_by_day={
                    "monday": ["09:00"],
                    "wednesday": ["10:00"],
                    "today": ["16:30"],
                },
            ),
            "clogbusters": ProviderProfile(
                provider_id="clogbusters",
                name="ClogBusters Co.",
                protocol=Protocol.MCP,
                priority=6,
                rating=4.4,
                response_minutes=40,
                service_categories=["plumbing"],
                zipcodes=["14214", "10001"],
                supports_emergency=False,
                service_radius_note="Northeast",
                schedule_by_day={
                    "monday": ["09:00", "15:00"],
                    "thursday": ["10:00"],
                },
            ),
            "drainhero": ProviderProfile(
                provider_id="drainhero",
                name="DrainHero Services",
                protocol=Protocol.API,
                priority=7,
                rating=4.3,
                response_minutes=42,
                service_categories=["plumbing"],
                zipcodes=["14214", "30301"],
                supports_emergency=False,
                service_radius_note="National franchise",
                schedule_by_day={
                    "wednesday": ["14:00"],
                },
            ),
            "lakesidepipes": ProviderProfile(
                provider_id="lakesidepipes",
                name="Lakeside Pipes",
                protocol=Protocol.API,
                priority=8,
                rating=4.2,
                response_minutes=50,
                service_categories=["plumbing"],
                zipcodes=["14214", "44114"],
                supports_emergency=False,
                service_radius_note="Lake region",
                schedule_by_day={
                    "friday": ["18:00"],
                },
            ),
            "metroplumb": ProviderProfile(
                provider_id="metroplumb",
                name="MetroPlumb 24x7",
                protocol=Protocol.API,
                priority=2,
                rating=4.9,
                response_minutes=17,
                service_categories=["plumbing"],
                zipcodes=["10001", "11201"],
                supports_emergency=True,
                service_radius_note="Urban markets",
                schedule_by_day={
                    "monday": ["10:00"],
                    "today": ["19:00"],
                },
            ),
        }

    def plumbing_candidates(self, zipcode: str) -> list[ProviderProfile]:
        return [provider for provider in self.providers.values() if "plumbing" in provider.service_categories and provider.can_service(zipcode)]

    def score_plumbing_candidates(self, booking: BookingRequest) -> list[dict]:
        candidates = []
        for provider in self.plumbing_candidates(booking.zipcode):
            score = 0.0
            reasons: list[str] = []
            score += max(0, 25 - provider.priority * 2)
            reasons.append(f"priority tier {provider.priority}")
            score += round(provider.rating * 10, 1)
            reasons.append(f"rating {provider.rating:.1f}")
            score += max(0, 25 - provider.response_minutes / 2)
            reasons.append(f"response {provider.response_minutes}m")
            if booking.zipcode in provider.zipcodes:
                score += 30
                reasons.append("serves requested ZIP")
            if booking.preferred_day and provider.supports_day(booking.preferred_day):
                score += 10
                reasons.append(f"has slots on {booking.preferred_day.lower()}")
            if provider.has_requested_slot(booking):
                score += 35
                reasons.append("matches requested service window")
            elif booking.preferred_time or booking.preferred_day:
                score -= 10
                reasons.append("does not match requested window")
            if booking.urgency == "emergency":
                if provider.supports_emergency:
                    score += 25
                    reasons.append("supports emergency dispatch")
                else:
                    score -= 20
                    reasons.append("no emergency dispatch")
            candidates.append(
                {
                    "provider_id": provider.provider_id,
                    "provider_name": provider.name,
                    "protocol": provider.protocol.value,
                    "score": round(score, 2),
                    "match_reasons": reasons,
                    "supports_emergency": provider.supports_emergency,
                    "response_minutes": provider.response_minutes,
                    "rating": provider.rating,
                    "priority": provider.priority,
                }
            )
        candidates.sort(key=lambda item: (-item["score"], item["priority"], item["response_minutes"], item["provider_name"]))
        for index, candidate in enumerate(candidates, start=1):
            candidate["rank"] = index
        return candidates

    def get(self, provider_id: str) -> ProviderProfile:
        return self.providers[provider_id]
