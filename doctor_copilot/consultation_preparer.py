"""Prepare consultation-oriented sections for a medical brief."""

from typing import Any

from doctor_copilot.constants import DEFAULT_FOLLOWUP_RECOMMENDATION, DEFAULT_RECOMMENDED_SPECIALIZATION


class ConsultationPreparer:
    """Collect and format key consultation details for the doctor."""

    @staticmethod
    def prepare(payload: dict[str, Any]) -> dict[str, Any]:
        """Prepare the main consultation sections."""
        latest_analysis = payload.get("latest_analysis") or {}
        medical_history = payload.get("medical_history") or []
        current_medications = payload.get("current_medications") or []
        allergies = payload.get("allergies") or []
        nutrition_assessment = payload.get("nutrition_assessment") or {}
        emergency_history = payload.get("emergency_history") or []
        timeline = payload.get("health_timeline") or []

        chief_complaint = latest_analysis.get("predicted_condition") or "Clinical evaluation requested"
        medical_history_summary = ", ".join(
            item.get("disease") or item.get("condition") or str(item)
            for item in medical_history[:3]
        ) or "No notable history"
        current_medications_summary = [
            item.get("medicine_name") or item.get("name") or str(item)
            for item in current_medications[:5]
        ]
        allergy_summary = [
            item.get("allergy_name") or item.get("name") or str(item)
            for item in allergies[:5]
        ]
        nutrition_summary = nutrition_assessment.get("nutrition_status") or "No nutrition assessment available"
        risk_summary = f"Risk level: {latest_analysis.get('risk_level', 'unknown')}"
        suggested_tests = [
            "CBC",
            "Basic metabolic panel",
        ] if latest_analysis.get("risk_level") == "high" else ["Routine vitals review"]
        suggested_followups = [DEFAULT_FOLLOWUP_RECOMMENDATION]
        recent_emergency_events = [
            item.get("severity") or item.get("event_type") or str(item)
            for item in emergency_history[:3]
        ]
        health_score = payload.get("health_score", 0)

        return {
            "patient_summary": f"Patient profile prepared from the latest available clinical context. Health score {health_score}.",
            "chief_complaint": f"Chief complaint: {chief_complaint}",
            "medical_history_summary": f"History: {medical_history_summary}",
            "current_medications": current_medications_summary,
            "known_allergies": allergy_summary,
            "nutrition_summary": f"Nutrition: {nutrition_summary}",
            "latest_ai_findings": latest_analysis.get("ai_explanation") or "No AI findings available.",
            "risk_summary": risk_summary,
            "suggested_tests": suggested_tests,
            "suggested_followups": suggested_followups,
            "recent_emergency_events": recent_emergency_events,
            "health_score": health_score,
            "ai_confidence": payload.get("ai_confidence") or 85,
            "clinical_notes": f"Timeline entries reviewed: {len(timeline)}",
            "doctor_preparation_notes": "Review the current symptoms, medication list, allergies, and latest AI analysis before consultation.",
            "recommended_specialization": payload.get("recommended_specialization") or DEFAULT_RECOMMENDED_SPECIALIZATION,
        }
