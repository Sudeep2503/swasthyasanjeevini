"""Map triage signals to a configurable severity category."""

from emergency_engine.constants import TRIAGE_LEVELS


class SeverityClassifier:
    """Return the appropriate triage level and severity label."""

    @staticmethod
    def classify(emergency_detected: bool, reasons: list[str]) -> tuple[str, str, str, str]:
        """Return triage level, severity, action, and specialization."""
        lowered_reasons = [reason.lower() for reason in reasons]
        if emergency_detected and any("critical" in reason or "immediate" in reason for reason in lowered_reasons):
            level = "Level 1"
        elif emergency_detected and any("high-risk symptom" in reason or "high severity risk" in reason or "very low blood pressure" in reason or "very high fever" in reason for reason in lowered_reasons):
            level = "Level 1"
        elif emergency_detected and any("high" in reason or "minutes" in reason for reason in lowered_reasons):
            level = "Level 2"
        elif emergency_detected:
            level = "Level 3"
        elif reasons:
            level = "Level 4"
        else:
            level = "Level 5"

        config = TRIAGE_LEVELS[level]
        return level, config["severity"], config["action"], config["recommended_specialization"]
