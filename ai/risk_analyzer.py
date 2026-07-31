"""Evaluate clinical risk from symptom context and historical factors."""

from ai.constants import EMERGENCY_KEYWORDS


class RiskAnalyzer:
    """Map symptom context into a risk level and emergency status."""

    @staticmethod
    def analyze(symptoms: list[str], pain_level: int | None = None, bp: str | None = None) -> dict:
        """Generate a risk assessment based on symptoms, pain severity, and blood pressure."""
        normalized_symptoms = [s.lower() for s in symptoms]
        emergency_detected = any(keyword in " ".join(normalized_symptoms) for keyword in EMERGENCY_KEYWORDS)
        if pain_level and pain_level >= 8:
            emergency_detected = True
        if bp:
            try:
                systolic = int(bp.split("/")[0])
                if systolic >= 180:
                    emergency_detected = True
            except (ValueError, IndexError):
                pass

        if emergency_detected:
            risk_level = "High"
        elif pain_level and pain_level >= 5:
            risk_level = "Medium"
        else:
            risk_level = "Low"

        return {
            "risk_level": risk_level,
            "emergency_detected": emergency_detected,
        }
