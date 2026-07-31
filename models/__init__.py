"""Central model exports for the MediPilot AI database layer.

This module imports every declarative model so Flask-SQLAlchemy and
Flask-Migrate can discover them consistently.
"""

from app.extensions import db
from models.ai_symptom_analysis import AISymptomAnalysis
from models.allergy import Allergy
from models.appointment import Appointment
from models.doctor import Doctor
from models.doctor_brief import DoctorBrief
from models.emergency_event import EmergencyEvent
from models.health_timeline import HealthTimeline
from models.lab_report import LabReport
from models.medical_history import MedicalHistory
from models.medication import Medication
from models.notification import Notification
from models.nutrition_assessment import NutritionAssessment
from models.user import User
from models.vaccination import Vaccination
from models.enums import (
    AppointmentStatusEnum,
    AppointmentTypeEnum,
    EmergencyStatusEnum,
    GenderEnum,
    MedicalStatusEnum,
    NotificationTypeEnum,
    NutritionStatusEnum,
    PriorityLevelEnum,
    RiskLevelEnum,
    SeverityEnum,
)

__all__ = [
    "db",
    "User",
    "Doctor",
    "Appointment",
    "MedicalHistory",
    "Allergy",
    "Medication",
    "LabReport",
    "Vaccination",
    "AISymptomAnalysis",
    "NutritionAssessment",
    "EmergencyEvent",
    "DoctorBrief",
    "HealthTimeline",
    "Notification",
    "GenderEnum",
    "AppointmentTypeEnum",
    "AppointmentStatusEnum",
    "PriorityLevelEnum",
    "SeverityEnum",
    "RiskLevelEnum",
    "EmergencyStatusEnum",
    "NotificationTypeEnum",
    "MedicalStatusEnum",
    "NutritionStatusEnum",
]
