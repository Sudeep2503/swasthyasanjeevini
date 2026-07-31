"""Logging utilities for AI provider activity."""

import logging
from datetime import datetime, timezone
from typing import Any


logger = logging.getLogger("ai.providers")


class AILogger:
    """Emit consistent provider telemetry for observability."""

    @staticmethod
    def log_event(event: str, **context: Any) -> None:
        """Log an AI provider event with contextual metadata."""
        payload = {"event": event, "timestamp": datetime.now(timezone.utc).isoformat(), **context}
        logger.info(payload)
