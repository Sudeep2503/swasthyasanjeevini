"""Normalize and structure patient symptom inputs."""

from typing import Any


class SymptomProcessor:
    """Normalize symptom text into a consistent internal representation."""

    @staticmethod
    def normalize(symptoms: list[str], duration: str | None = None, pain_level: int | None = None) -> dict[str, Any]:
        """Clean and normalize the incoming symptom payload."""
        normalized_symptoms = [item.strip().lower() for item in symptoms if item and str(item).strip()]
        return {
            "symptoms": normalized_symptoms,
            "duration": (duration or "unknown").strip(),
            "pain_level": pain_level,
        }
