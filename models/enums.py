"""Shared enum types for MediPilot AI database models."""

from enum import Enum


class GenderEnum(str, Enum):
    """Supported gender values for user profiles."""

    MALE = "male"
    FEMALE = "female"
    OTHER = "other"
    PREFER_NOT_TO_SAY = "prefer_not_to_say"


class AppointmentTypeEnum(str, Enum):
    """Supported appointment categories."""

    CONSULTATION = "consultation"
    FOLLOW_UP = "follow_up"
    EMERGENCY = "emergency"
    TELEMEDICINE = "telemedicine"


class AppointmentStatusEnum(str, Enum):
    """Lifecycle states for appointments."""

    PENDING = "pending"
    CONFIRMED = "confirmed"
    CANCELLED = "cancelled"
    COMPLETED = "completed"
    RESCHEDULED = "rescheduled"


class PriorityLevelEnum(str, Enum):
    """Patient-priority levels for appointments."""

    LOW = "low"
    MEDIUM = "medium"
    HIGH = "high"
    EMERGENCY = "emergency"


class SeverityEnum(str, Enum):
    """General severity classification."""

    LOW = "low"
    MODERATE = "moderate"
    HIGH = "high"
    CRITICAL = "critical"


class RiskLevelEnum(str, Enum):
    """Clinical risk level classification."""

    LOW = "low"
    MEDIUM = "medium"
    HIGH = "high"
    CRITICAL = "critical"


class EmergencyStatusEnum(str, Enum):
    """Status of emergency events."""

    OPEN = "open"
    IN_PROGRESS = "in_progress"
    RESOLVED = "resolved"
    CLOSED = "closed"


class NotificationTypeEnum(str, Enum):
    """Notification category used in the platform."""

    INFO = "info"
    WARNING = "warning"
    ALERT = "alert"
    REMINDER = "reminder"


class MedicalStatusEnum(str, Enum):
    """Status for medical history items."""

    ACTIVE = "active"
    RESOLVED = "resolved"
    CHRONIC = "chronic"
    UNDER_TREATMENT = "under_treatment"


class NutritionStatusEnum(str, Enum):
    """Nutrition assessment outcome status."""

    OPTIMAL = "optimal"
    NEEDS_IMPROVEMENT = "needs_improvement"
    AT_RISK = "at_risk"
    CRITICAL = "critical"
