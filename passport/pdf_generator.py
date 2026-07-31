"""Generate a structured, PDF-ready report payload for a passport."""

from __future__ import annotations

from typing import Any


class PDFGenerator:
    """Create a report body suitable for downstream PDF rendering."""

    def generate(self, passport: dict[str, Any]) -> dict[str, Any]:
        """Build a structured report payload."""
        payload = passport.get("payload") or {}
        return {
            "title": "Health Passport Report",
            "patient_summary": payload.get("patient_profile", {}).get("name") or "Patient",
            "medical_history": payload.get("medical_history_summary") or "No medical history available",
            "latest_ai_findings": payload.get("latest_analysis", {}).get("ai_explanation") or "No AI findings available",
            "health_score": payload.get("health_score"),
            "current_medications": payload.get("current_medications"),
            "allergies": payload.get("known_allergies"),
            "nutrition_summary": payload.get("nutrition_summary"),
            "doctor_copilot_summary": payload.get("doctor_copilot_summary") or "No doctor copilot summary available",
            "emergency_information": payload.get("emergency_information"),
            "appointments": payload.get("recent_appointments"),
            "generated_at": passport.get("created_at"),
            "version": passport.get("version"),
        }
