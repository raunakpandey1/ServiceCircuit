from __future__ import annotations

from agent_marketplace.schemas import JobCategory


def normalize_problem_text(text: str, language: str) -> str:
    normalized = text.lower().strip()
    replacements = {
        "es": {
            "fuga": "leak",
            "tubería": "pipe",
            "tuberia": "pipe",
            "fregadero": "sink",
            "grifo": "faucet",
            "inodoro": "toilet",
            "electricidad": "electrical",
        },
        "hi": {
            "leak": "leak",
            "nal": "tap",
            "nalka": "tap",
            "pipe": "pipe",
            "pani": "water",
            "bijli": "electrical",
            "toilet": "toilet",
            "sink": "sink",
        },
    }
    for source, target in replacements.get(language, {}).items():
        normalized = normalized.replace(source, target)
    return normalized


MESSAGES = {
    "en": {
        "booked": "Booked with {provider} for {scheduled_for}.",
        "escalated": "I could not complete the booking automatically. A human dispatcher has been notified with ticket {ticket_id}.",
        "unsupported": "This looks like a {category} issue, so I did not send it to a plumbing business. A human dispatcher has been notified with ticket {ticket_id}.",
    },
    "es": {
        "booked": "Reservado con {provider} para {scheduled_for}.",
        "escalated": "No pude completar la reserva automáticamente. Un agente humano fue notificado con el ticket {ticket_id}.",
        "unsupported": "Esto parece un problema de {category}, así que no lo envié a una empresa de plomería. Un agente humano fue notificado con el ticket {ticket_id}.",
    },
    "hi": {
        "booked": "{provider} ke saath {scheduled_for} ke liye booking ho gayi hai.",
        "escalated": "Main booking automatic tareeke se complete nahin kar saka. Human dispatcher ko ticket {ticket_id} ke saath notify kar diya gaya hai.",
        "unsupported": "Yeh {category} issue lag raha hai, isliye maine ise plumbing business ko nahin bheja. Human dispatcher ko ticket {ticket_id} ke saath notify kar diya gaya hai.",
    },
}


def localize_success(language: str, provider: str, scheduled_for: str) -> str:
    template = MESSAGES.get(language, MESSAGES["en"])["booked"]
    return template.format(provider=provider, scheduled_for=scheduled_for)



def localize_escalation(language: str, ticket_id: str) -> str:
    template = MESSAGES.get(language, MESSAGES["en"])["escalated"]
    return template.format(ticket_id=ticket_id)



def localize_unsupported(language: str, category: JobCategory, ticket_id: str) -> str:
    template = MESSAGES.get(language, MESSAGES["en"])["unsupported"]
    return template.format(category=category.value, ticket_id=ticket_id)
