"""Configuration constants for the emergency intelligence module."""

TRIAGE_LEVELS = {
    "Level 1": {"severity": "Critical", "action": "Go to the nearest emergency department immediately.", "recommended_specialization": "Emergency Medicine"},
    "Level 2": {"severity": "High Risk", "action": "Seek urgent medical attention within minutes.", "recommended_specialization": "Emergency Medicine"},
    "Level 3": {"severity": "Moderate", "action": "Book a medical consultation today.", "recommended_specialization": "General Physician"},
    "Level 4": {"severity": "Low Risk", "action": "Schedule a routine consultation soon.", "recommended_specialization": "General Physician"},
    "Level 5": {"severity": "Self Care", "action": "Monitor symptoms and rest at home.", "recommended_specialization": "General Physician"},
}

HIGH_RISK_SYMPTOMS = {
    "chest pain",
    "difficulty breathing",
    "shortness of breath",
    "loss of consciousness",
    "stroke",
    "severe bleeding",
    "anaphylaxis",
    "fainting",
    "seizure",
}

HIGH_RISK_VITALS = {
    "fever": 40.0,
    "blood_pressure": 70.0,
}
