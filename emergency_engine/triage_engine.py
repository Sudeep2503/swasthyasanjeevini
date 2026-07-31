"""Coordinate emergency detection and triage classification."""

from emergency_engine.emergency_detector import EmergencyDetector
from emergency_engine.severity_classifier import SeverityClassifier


class TriageEngine:
    """Orchestrate the emergency assessment workflow."""

    @staticmethod
    def evaluate(payload: dict) -> dict:
        """Return the full triage assessment payload."""
        emergency_detected, reasons = EmergencyDetector.detect(payload)
        triage_level, severity, action, specialization = SeverityClassifier.classify(emergency_detected, reasons)
        return {
            "emergency_detected": emergency_detected,
            "triage_level": triage_level,
            "severity": severity,
            "recommended_action": action,
            "recommended_specialization": specialization,
            "reasoning": reasons or ["No immediate emergency indicators detected."],
        }
