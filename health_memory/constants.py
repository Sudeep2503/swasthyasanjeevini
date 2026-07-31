"""Configuration constants for the health memory module."""

EVENT_TYPES = {
    "ai_analysis": "AI Analysis Completed",
    "medication_started": "Medication Started",
    "medication_stopped": "Medication Stopped",
    "vaccination_taken": "Vaccination Taken",
    "lab_report_uploaded": "Lab Report Uploaded",
    "appointment_completed": "Appointment Completed",
    "medical_condition_added": "Medical Condition Added",
    "allergy_added": "Allergy Added",
    "nutrition_assessment_updated": "Nutrition Assessment Updated",
    "doctor_diagnosis": "Future Doctor Diagnosis",
}

HEALTH_SCORE_WEIGHTS = {
    "chronic_disease": 0.25,
    "risk_level": 0.25,
    "vaccination": 0.15,
    "nutrition": 0.15,
    "recent_events": 0.10,
    "hospital_visits": 0.10,
}
