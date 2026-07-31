"""Configuration constants for the doctor recommendation engine."""

WEIGHTS = {
    "specialization_match": 0.40,
    "experience": 0.15,
    "rating": 0.15,
    "availability": 0.10,
    "location": 0.10,
    "consultation_fee": 0.05,
    "confidence_adjustment": 0.05,
}

MAX_SCORE = 100
MIN_SCORE = 0

SPECIALIZATION_ALIASES = {
    "cardiologist": "Cardiologist",
    "heart": "Cardiologist",
    "neurologist": "Neurologist",
    "brain": "Neurologist",
    "dermatologist": "Dermatologist",
    "skin": "Dermatologist",
    "pulmonologist": "Pulmonologist",
    "lungs": "Pulmonologist",
    "gynecologist": "Gynecologist",
    "women health": "Gynecologist",
    "general physician": "General Physician",
    "general": "General Physician",
}
