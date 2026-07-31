"""Business service for appointment booking, rescheduling, cancellation, and history."""

from datetime import datetime

from app.extensions import db
from appointment_engine.appointment_logger import AppointmentLogger
from appointment_engine.appointment_scheduler import AppointmentScheduler
from appointment_engine.appointment_validator import AppointmentValidator
from appointment_engine.availability_engine import AvailabilityEngine
from appointment_engine.conflict_detector import ConflictDetector
from appointment_engine.notification_builder import NotificationBuilder
from appointment_engine.priority_engine import PriorityEngine
from models.appointment import Appointment
from models.doctor import Doctor
from models.enums import AppointmentStatusEnum, AppointmentTypeEnum, PriorityLevelEnum


class AppointmentService:
    """Coordinate appointment lifecycle workflows and business rules."""

    def __init__(self) -> None:
        self.validator = AppointmentValidator()
        self.conflict_detector = ConflictDetector()
        self.availability_engine = AvailabilityEngine()
        self.priority_engine = PriorityEngine()
        self.scheduler = AppointmentScheduler()
        self.logger = AppointmentLogger()
        self.notification_builder = NotificationBuilder()

    def validate_booking_payload(self, payload: dict) -> dict:
        """Validate and normalize a booking payload."""
        return self.validator.validate_booking_payload(payload)

    def book_appointment(self, user_id: int, payload: dict) -> dict:
        """Create a new appointment after business and conflict validation."""
        normalized = self.validate_booking_payload(payload)
        doctor = Doctor.query.get(normalized["doctor_id"])
        if not doctor:
            raise ValueError("Invalid doctor")

        if self.conflict_detector.has_doctor_conflict(
            doctor_id=normalized["doctor_id"],
            appointment_date=normalized["appointment_date"],
            appointment_time=normalized["appointment_time"],
        ):
            raise ValueError("Doctor slot is not available")

        if self.conflict_detector.has_patient_conflict(
            user_id=user_id,
            appointment_date=normalized["appointment_date"],
            appointment_time=normalized["appointment_time"],
        ):
            raise ValueError("Patient already has an overlapping appointment")

        priority_level = self.priority_engine.assign_priority(user_id=user_id, notes=normalized.get("notes"))
        appointment = self.scheduler.create_appointment(
            user_id=user_id,
            doctor_id=normalized["doctor_id"],
            appointment_date=normalized["appointment_date"],
            appointment_time=normalized["appointment_time"],
            appointment_type=normalized["appointment_type"],
            notes=normalized.get("notes", ""),
            priority_level=priority_level,
            ai_recommended=False,
        )

        self.logger.build_log("Appointment Created", user_id, normalized["doctor_id"], appointment.id)
        notification = self.notification_builder.build_notification("Appointment Booked", appointment)
        return {
            "appointment": appointment,
            "notification": notification,
            "priority_level": priority_level,
        }

    def reschedule_appointment(self, appointment_id: int, payload: dict) -> Appointment:
        """Reschedule an appointment and preserve audit information."""
        appointment = Appointment.query.get(appointment_id)
        if not appointment:
            raise ValueError("Appointment not found")

        normalized = self.validate_booking_payload(payload)
        appointment.appointment_date = normalized["appointment_date"]
        appointment.appointment_time = normalized["appointment_time"]
        appointment.doctor_id = normalized["doctor_id"]
        appointment.status = AppointmentStatusEnum.RESCHEDULED
        db.session.commit()
        self.logger.build_log("Appointment Rescheduled", appointment.user_id, appointment.doctor_id, appointment.id)
        return appointment

    def cancel_appointment(self, appointment_id: int, reason: str, cancelled_by: str) -> Appointment:
        """Cancel an appointment and record the cancellation context."""
        appointment = Appointment.query.get(appointment_id)
        if not appointment:
            raise ValueError("Appointment not found")

        appointment.status = AppointmentStatusEnum.CANCELLED
        appointment.notes = f"{appointment.notes or ''}\nCancellation reason: {reason}".strip()
        appointment.cancelled_by = cancelled_by
        appointment.cancelled_at = datetime.utcnow()
        db.session.commit()
        self.logger.build_log("Appointment Cancelled", appointment.user_id, appointment.doctor_id, appointment.id)
        return appointment

    def get_appointment(self, appointment_id: int) -> Appointment | None:
        """Fetch a single appointment by id."""
        return Appointment.query.get(appointment_id)

    def get_history(self, user_id: int) -> list[Appointment]:
        """Return past appointments for the user."""
        return (
            Appointment.query.filter_by(user_id=user_id)
            .filter(Appointment.status.in_([AppointmentStatusEnum.CANCELLED, AppointmentStatusEnum.COMPLETED, AppointmentStatusEnum.RESCHEDULED]))
            .order_by(Appointment.appointment_date.desc(), Appointment.appointment_time.desc())
            .all()
        )

    def get_upcoming(self, user_id: int) -> list[Appointment]:
        """Return future appointments ordered by date and time."""
        return (
            Appointment.query.filter_by(user_id=user_id)
            .filter(Appointment.status.in_([AppointmentStatusEnum.SCHEDULED, AppointmentStatusEnum.CONFIRMED]))
            .order_by(Appointment.appointment_date.asc(), Appointment.appointment_time.asc())
            .all()
        )

    def get_available_slots(self, doctor_id: int, appointment_date) -> list[dict]:
        """Generate available slots for a doctor on the chosen date."""
        return self.availability_engine.generate_slots(doctor_id, appointment_date)
