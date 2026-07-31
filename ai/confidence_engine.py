"""Compute a confidence score for the AI reasoning output."""

from typing import Any


class ConfidenceEngine:
    """Generate an interpretable confidence score for the analysis output."""

    @staticmethod
    def calculate(symptoms: list[str], medical_history: list[dict[str, Any]], nutrition: dict[str, Any]) -> int:
        """Compute a score from available evidence and context richness."""
        base_score = 70
        if symptoms:
            base_score += min(10, len(symptoms) * 2)
        if medical_history:
            base_score += 8
        if nutrition.get("nutrition_status") not in {None, "not_available"}:
            base_score += 5
        return min(98, base_score)
