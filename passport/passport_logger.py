"""Logging helpers for health passport events."""

from __future__ import annotations

import logging
from typing import Any

logger = logging.getLogger(__name__)


class PassportLogger:
    """Record passport lifecycle events with structured metadata."""

    def log(self, event: str, user_id: int, passport: dict[str, Any] | None = None) -> None:
        """Emit a log entry for a passport event."""
        passport_id = passport.get("passport_id") if passport else None
        logger.info("Passport event=%s user_id=%s passport_id=%s", event, user_id, passport_id)
