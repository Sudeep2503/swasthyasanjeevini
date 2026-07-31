"""Log health memory events for audit and observability."""

from datetime import datetime, timezone


class TimelineLogger:
    """Create lightweight structured log entries for health memory actions."""

    @staticmethod
    def build_log(action: str, user_id: int, processing_time_ms: int | None = None) -> dict:
        """Return a serializable log entry."""
        return {
            "action": action,
            "user_id": user_id,
            "processing_time_ms": processing_time_ms,
            "timestamp": datetime.now(timezone.utc).isoformat(),
        }
