"""Format the final AI analysis response into a structured payload."""

from typing import Any


class ResponseFormatter:
    """Translate internal reasoning output into the API response schema."""

    @staticmethod
    def format_result(
        risk_level: str,
        confidence_score: int,
        possible_conditions: list[str],
        recommended_specialization: str,
        recommended_tests: list[str],
        emergency_detected: bool,
        reasoning: dict[str, Any],
        explanation: str,
    ) -> dict[str, Any]:
        """Return the final JSON structure expected by the frontend and API clients."""
        return {
            "risk_level": risk_level,
            "confidence_score": confidence_score,
            "possible_conditions": possible_conditions,
            "recommended_specialization": recommended_specialization,
            "recommended_tests": recommended_tests,
            "emergency_detected": emergency_detected,
            "reasoning": reasoning,
            "ai_explanation": explanation,
        }
