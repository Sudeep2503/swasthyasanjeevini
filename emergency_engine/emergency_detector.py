"""Detect emergency signals from symptoms, history, and AI analysis context."""

from typing import Any

from emergency_engine.constants import HIGH_RISK_SYMPTOMS, HIGH_RISK_VITALS


class EmergencyDetector:
    """Return a boolean-based emergency detection signal using patient context."""

    @staticmethod
    def detect(payload: dict[str, Any]) -> tuple[bool, list[str]]:
        """Inspect patient context and return emergency detection plus reasoning."""
        reasons: list[str] = []
        symptoms = [str(item).lower() for item in payload.get("symptoms", [])]
        latest_analysis = payload.get("latest_analysis") or {}
        risk_level = str(latest_analysis.get("risk_level", "")).lower() if isinstance(latest_analysis, dict) else ""
        medical_history = payload.get("medical_history") or []
        vital_signs = payload.get("vital_signs") or {}

        if any(symptom in HIGH_RISK_SYMPTOMS for symptom in symptoms):
            reasons.append("High-risk symptom detected.")

        if risk_level in {"high", "critical"}:
            reasons.append("Latest AI analysis indicates high severity risk.")

        if any("heart" in str(item.get("disease", "")).lower() or "cancer" in str(item.get("disease", "")).lower() for item in medical_history if isinstance(item, dict)):
            reasons.append("Critical medical history present.")

        fever = None
        blood_pressure = None
        if isinstance(vital_signs, dict):
            fever = vital_signs.get("fever")
            blood_pressure = vital_signs.get("blood_pressure")

        if fever is not None:
            try:
                if float(fever) >= HIGH_RISK_VITALS["fever"]:
                    reasons.append("Very high fever detected.")
            except (TypeError, ValueError):
                pass

        if blood_pressure is not None:
            try:
                if float(str(blood_pressure).split("/")[0]) <= HIGH_RISK_VITALS["blood_pressure"]:
                    reasons.append("Very low blood pressure detected.")
            except (TypeError, ValueError):
                pass

        emergency_detected = bool(reasons)
        return emergency_detected, reasons
