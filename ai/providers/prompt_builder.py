"""Prompt construction utilities for the AI provider layer."""

from typing import Any


class PromptBuilder:
    """Build a provider-agnostic prompt from patient context."""

    @staticmethod
    def build(context: dict[str, Any]) -> str:
        """Construct a single prompt string from the patient analysis context."""
        symptoms = ", ".join(context.get("symptoms", []))
        medical_history = context.get("medical_history", [])
        medications = context.get("medications", [])
        allergies = context.get("allergies", [])
        nutrition = context.get("nutrition", {})

        history_text = "; ".join(
            f"{item.get('disease', 'unknown')} ({item.get('status', 'unknown')})"
            for item in medical_history
        ) or "No known history"
        medication_text = "; ".join(
            item.get("medicine_name", "unknown") for item in medications
        ) or "No current medications"
        allergy_text = "; ".join(
            item.get("allergy_name", "unknown") for item in allergies
        ) or "No documented allergies"

        prompt = (
            "You are MediPilot AI Clinical Reasoning Engine. "
            "Return JSON only with the following keys: possible_conditions, "
            "risk_level, confidence_score, recommended_specialization, "
            "recommended_tests, emergency_detected, explanation. "
            f"Patient symptoms: {symptoms}. "
            f"Duration: {context.get('duration', 'unknown')}. "
            f"Pain level: {context.get('pain_level', 'unknown')}. "
            f"Vital signs: {context.get('vitals', 'not provided')}. "
            f"Medical history: {history_text}. "
            f"Current medications: {medication_text}. "
            f"Allergies: {allergy_text}. "
            f"Nutrition assessment: {nutrition.get('nutrition_status', 'not available')}. "
            f"Additional notes: {context.get('additional_notes', 'none')}."
        )
        return prompt
