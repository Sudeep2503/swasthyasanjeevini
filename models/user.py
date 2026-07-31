"""User model for MediPilot AI.

This model stores the core patient profile and contact details required by
healthcare workflows, appointments, and AI assessments.
"""

from datetime import datetime, timezone

from app.extensions import db
from models.enums import GenderEnum


class User(db.Model):
    """Represents a patient or end-user in the platform."""

    __tablename__ = "users"
    __table_args__ = (
        db.Index("ix_users_email", "email", unique=True),
        db.Index("ix_users_phone", "phone"),
    )

    id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    full_name = db.Column(db.String(150), nullable=False, index=True)
    email = db.Column(db.String(255), nullable=False, unique=True, index=True)
    password_hash = db.Column(db.String(255), nullable=False)
    phone = db.Column(db.String(20), nullable=True, index=True)
    age = db.Column(db.Integer, nullable=True)
    gender = db.Column(db.Enum(GenderEnum, native_enum=False), nullable=True)
    blood_group = db.Column(db.String(10), nullable=True)
    height = db.Column(db.Float, nullable=True)
    weight = db.Column(db.Float, nullable=True)
    bmi = db.Column(db.Float, nullable=True)
    profile_photo = db.Column(db.String(500), nullable=True)
    emergency_contact_name = db.Column(db.String(150), nullable=True)
    emergency_contact_phone = db.Column(db.String(20), nullable=True)
    address = db.Column(db.Text, nullable=True)
    city = db.Column(db.String(100), nullable=True, index=True)
    state = db.Column(db.String(100), nullable=True, index=True)
    country = db.Column(db.String(100), nullable=True, index=True)
    created_at = db.Column(
        db.DateTime(timezone=True),
        default=lambda: datetime.now(timezone.utc),
        nullable=False,
    )
    updated_at = db.Column(
        db.DateTime(timezone=True),
        default=lambda: datetime.now(timezone.utc),
        onupdate=lambda: datetime.now(timezone.utc),
        nullable=False,
    )

    appointments = db.relationship(
        "Appointment",
        back_populates="user",
        cascade="all, delete-orphan",
        lazy="select",
    )
    medical_histories = db.relationship(
        "MedicalHistory",
        back_populates="user",
        cascade="all, delete-orphan",
        lazy="select",
    )
    allergies = db.relationship(
        "Allergy",
        back_populates="user",
        cascade="all, delete-orphan",
        lazy="select",
    )
    medications = db.relationship(
        "Medication",
        back_populates="user",
        cascade="all, delete-orphan",
        lazy="select",
    )
    lab_reports = db.relationship(
        "LabReport",
        back_populates="user",
        cascade="all, delete-orphan",
        lazy="select",
    )
    vaccinations = db.relationship(
        "Vaccination",
        back_populates="user",
        cascade="all, delete-orphan",
        lazy="select",
    )
    ai_analyses = db.relationship(
        "AISymptomAnalysis",
        back_populates="user",
        cascade="all, delete-orphan",
        lazy="select",
    )
    nutrition_assessments = db.relationship(
        "NutritionAssessment",
        back_populates="user",
        cascade="all, delete-orphan",
        lazy="select",
    )
    emergency_events = db.relationship(
        "EmergencyEvent",
        back_populates="user",
        cascade="all, delete-orphan",
        lazy="select",
    )
    doctor_briefs = db.relationship(
        "DoctorBrief",
        back_populates="user",
        cascade="all, delete-orphan",
        lazy="select",
    )
    timeline_events = db.relationship(
        "HealthTimeline",
        back_populates="user",
        cascade="all, delete-orphan",
        lazy="select",
    )
    notifications = db.relationship(
        "Notification",
        back_populates="user",
        cascade="all, delete-orphan",
        lazy="select",
    )

    def __repr__(self) -> str:
        return f"<User id={self.id} full_name={self.full_name!r}>"
