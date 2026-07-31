"""Create alert payloads for emergency events."""

from typing import Any


class AlertGenerator:
    """Compose the alert payload returned to the client."""

    @staticmethod
    def build_alert(assessment: dict[str, Any], hospital_recommendation: dict[str, Any], contact_payload: dict[str, Any]) -> dict[str, Any]:
        """Build a complete emergency alert response payload."""
        return {
            "emergency_detected": assessment["emergency_detected"],
            "triage_level": assessment["triage_level"],
            "severity": assessment["severity"],
            "recommended_action": assessment["recommended_action"],
            "recommended_specialization": assessment["recommended_specialization"],
            "hospital_recommendation": hospital_recommendation,
            "notify_emergency_contact": contact_payload["notify_emergency_contact"],
            "ambulance_recommended": assessment["emergency_detected"],
            "reasoning": assessment["reasoning"],
        }
