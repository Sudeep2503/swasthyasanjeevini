"""Schedule and persist appointments using the appointment engine components."""

from datetime import datetime, timezone

from app.extensions import db
from models.appointment import Appointment
from models.enums import AppointmentStatusEnum, AppointmentTypeEnum, PriorityLevelEnum


class AppointmentScheduler:
    """Persist a normalized appointment record and its status metadata."""

    @staticmethod
    def create_appointment(user_id: int, doctor_id: int, appointment_date, appointment_time, appointment_type: str, notes: str, priority_level: str, ai_recommended: bool = False) -> Appointment:
        """Create a new appointment model instance and save it to the database."""
        appointment = Appointment(
            user_id=user_id,
            doctor_id=doctor_id,
            appointment_date=appointment_date,
            appointment_time=appointment_time,
            appointment_type=AppointmentTypeEnum(appointment_type.lower().replace(" ", "_")) if appointment_type.lower().replace(" ", "_") in {item.value for item in AppointmentTypeEnum} else AppointmentTypeEnum.CONSULTATION,
            priority_level=PriorityLevelEnum(priority_level.lower()) if priority_level.lower() in {item.value for item in PriorityLevelEnum} else PriorityLevelEnum.MEDIUM,
            status=AppointmentStatusEnum.CONFIRMED,
            ai_recommended=ai_recommended,
            notes=notes,
        )
        db.session.add(appointment)
        db.session.commit()
        return appointment
