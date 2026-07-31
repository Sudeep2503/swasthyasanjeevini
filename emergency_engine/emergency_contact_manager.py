"""Prepare emergency-contact notifications without sending them yet."""

from typing import Any


class EmergencyContactManager:
    """Create notification payloads for emergency contacts."""

    @staticmethod
    def build_contact_payload(user_id: int, contacts: list[dict[str, Any]]) -> dict[str, Any]:
        """Create a structured emergency-contact notification payload."""
        return {
            "user_id": user_id,
            "notify_emergency_contact": bool(contacts),
            "contacts": contacts,
            "channel": "placeholder",
            "message": "Emergency notification prepared for future SMS/Email integration.",
        }
