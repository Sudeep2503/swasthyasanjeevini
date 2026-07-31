"""Log emergency analysis events for audit and observability."""

from datetime import datetime, timezone


class EmergencyLogger:
    """Build structured log entries for emergency analysis and resolution."""

    @staticmethod
    def build_log(action: str, user_id: int, processing_time_ms: int | None = None, triage_level: str | None = None) -> dict:
        """Return a serializable log entry for the emergency workflow."""
        return {
            "action": action,
            "user_id": user_id,
            "triage_level": triage_level,
            "processing_time_ms": processing_time_ms,
            "timestamp": datetime.now(timezone.utc).isoformat(),
        }
