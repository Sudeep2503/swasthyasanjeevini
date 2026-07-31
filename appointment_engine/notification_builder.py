"""Create notification payloads for appointment lifecycle events."""

from typing import Any


class NotificationBuilder:
    """Prepare notification objects without sending them yet."""

    @staticmethod
    def build_notification(event: str, appointment: Any) -> dict[str, Any]:
        """Create a structured notification payload for the given event."""
        return {
            "event": event,
            "title": f"Appointment {event}",
            "message": f"Your appointment with Dr. {appointment.doctor_id} has been {event.lower()}.",
            "notification_type": "reminder" if event == "Upcoming Reminder" else "info",
        }
