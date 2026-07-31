"""Appointment model for scheduling and care coordination."""

from datetime import datetime, timezone

from app.extensions import db
from models.enums import AppointmentStatusEnum, AppointmentTypeEnum, PriorityLevelEnum


class Appointment(db.Model):
    """Represents a doctor-patient appointment record."""

    __tablename__ = "appointments"
    __table_args__ = (
        db.Index("ix_appointments_user_date", "user_id", "appointment_date"),
        db.Index("ix_appointments_doctor_date", "doctor_id", "appointment_date"),
        db.Index("ix_appointments_status", "status"),
    )

    id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    user_id = db.Column(
        db.Integer,
        db.ForeignKey("users.id", ondelete="CASCADE"),
        nullable=False,
        index=True,
    )
    doctor_id = db.Column(
        db.Integer,
        db.ForeignKey("doctors.id", ondelete="CASCADE"),
        nullable=False,
        index=True,
    )
    appointment_date = db.Column(db.Date, nullable=False, index=True)
    appointment_time = db.Column(db.Time, nullable=False)
    appointment_type = db.Column(
        db.Enum(AppointmentTypeEnum, native_enum=False),
        nullable=False,
        default=AppointmentTypeEnum.CONSULTATION,
    )
    priority_level = db.Column(
        db.Enum(PriorityLevelEnum, native_enum=False),
        nullable=False,
        default=PriorityLevelEnum.MEDIUM,
    )
    status = db.Column(
        db.Enum(AppointmentStatusEnum, native_enum=False),
        nullable=False,
        default=AppointmentStatusEnum.PENDING,
        index=True,
    )
    ai_recommended = db.Column(db.Boolean, nullable=False, default=False)
    notes = db.Column(db.Text, nullable=True)
    created_at = db.Column(
        db.DateTime(timezone=True),
        default=lambda: datetime.now(timezone.utc),
        nullable=False,
    )

    user = db.relationship("User", back_populates="appointments")
    doctor = db.relationship("Doctor", back_populates="appointments")
    doctor_brief = db.relationship(
        "DoctorBrief",
        back_populates="appointment",
        uselist=False,
        cascade="all, delete-orphan",
    )

    def __repr__(self) -> str:
        return f"<Appointment id={self.id} status={self.status!r}>"
