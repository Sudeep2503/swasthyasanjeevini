"""Audit logging helpers for appointment lifecycle events."""

from typing import Any


class AppointmentLogger:
    """Prepare lightweight audit log records for appointment actions."""

    @staticmethod
    def build_log(action: str, user_id: int, doctor_id: int, appointment_id: int | None = None) -> dict[str, Any]:
        """Return a serializable log entry for the action."""
        return {
            "action": action,
            "user_id": user_id,
            "doctor_id": doctor_id,
            "appointment_id": appointment_id,
            "timestamp": "auto",
        }
