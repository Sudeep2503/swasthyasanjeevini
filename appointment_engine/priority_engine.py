"""Assign appointment priority based on clinical context and urgency."""

from models.ai_symptom_analysis import AISymptomAnalysis
from models.enums import PriorityLevelEnum


class PriorityEngine:
    """Determine appointment priority using the latest AI analysis when available."""

    @staticmethod
    def assign_priority(user_id: int, notes: str | None = None) -> str:
        """Return a normalized priority string."""
        analysis = (
            AISymptomAnalysis.query.filter_by(user_id=user_id)
            .order_by(AISymptomAnalysis.created_at.desc())
            .first()
        )
        if analysis and getattr(analysis, "emergency_detected", False):
            return PriorityLevelEnum.EMERGENCY.value
        if notes and any(keyword in notes.lower() for keyword in ["pain", "severe", "urgent", "emergency"]):
            return PriorityLevelEnum.HIGH.value
        return PriorityLevelEnum.NORMAL.value
