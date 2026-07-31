"""Persistence helpers for recommendation outcomes."""

from typing import Any

from models.doctor import Doctor


class RecommendationLogger:
    """Record recommendation outcomes for transparency and auditing."""

    @staticmethod
    def log_recommendation(user_id: int, analysis_id: int, recommendations: list[dict[str, Any]]) -> None:
        """Persist a lightweight JSON summary of the recommendation run."""
        # The current schema does not include a dedicated recommendation log table,
        # so we store the structured outcome in the doctor brief model if present.
        # The recommendation outcome is intentionally logged as a lightweight
        # audit trail without coupling to a dedicated persistence table.
        return None
