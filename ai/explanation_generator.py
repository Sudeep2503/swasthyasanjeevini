"""Generate human-readable explanations for AI reasoning outputs."""

from typing import Any


class ExplanationGenerator:
    """Create a clear explanation summarizing the reasoning outcome."""

    @staticmethod
    def generate(symptoms: list[str], risk_level: str, emergency_detected: bool, medical_history: list[dict[str, Any]], nutrition: dict[str, Any]) -> str:
        """Compose a readable explanation that can later be replaced by an LLM."""
        history_summary = "available medical history" if medical_history else "limited medical history"
        nutrition_summary = nutrition.get("nutrition_status", "not_available")
        emergency_text = "urgent attention is recommended" if emergency_detected else "monitoring is advised"
        return (
            f"The analysis considered symptoms {', '.join(symptoms) or 'not provided'} alongside {history_summary}. "
            f"The current risk level is {risk_level.lower()} and {emergency_text}. "
            f"Nutrition context indicates {nutrition_summary}."
        )
