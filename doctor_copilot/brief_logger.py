"""Logging helpers for doctor copilot outputs."""

import logging
from typing import Any

logger = logging.getLogger(__name__)


class BriefLogger:
    """Central place to log doctor brief generation activity."""

    @staticmethod
    def log_generation(payload: dict[str, Any], brief: dict[str, Any]) -> None:
        """Emit a concise log for generated consultation briefs."""
        logger.info("Generated doctor brief for appointment %s with risk %s", payload.get("appointment_id"), brief.get("risk_summary"))
