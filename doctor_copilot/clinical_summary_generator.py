"""Generate a patient-level clinical summary section for the doctor brief."""

from typing import Any


class ClinicalSummaryGenerator:
    """Compose concise clinical context from the available patient data."""

    @staticmethod
    def build(payload: dict[str, Any]) -> str:
        """Create a plain-language patient summary."""
        latest_analysis = payload.get("latest_analysis") or {}
        symptoms = payload.get("symptoms") or []
        chief_complaint = latest_analysis.get("predicted_condition") or (symptoms[0] if symptoms else "No symptom data")
        age = payload.get("age") or "unknown"
        return f"Patient age {age} with {chief_complaint}. The latest AI analysis reports a {latest_analysis.get('risk_level', 'unknown')} risk level."
