"""Detect appointment conflicts and overlapping bookings."""

from datetime import datetime, timedelta

from models.appointment import Appointment
from models.enums import AppointmentStatusEnum


class ConflictDetector:
    """Prevent duplicate or overlapping appointments for patients and doctors."""

    @staticmethod
    def has_doctor_conflict(doctor_id: int, appointment_date, appointment_time, exclude_id: int | None = None) -> bool:
        """Return True if the doctor already has an overlapping slot booked."""
        query = Appointment.query.filter(
            Appointment.doctor_id == doctor_id,
            Appointment.appointment_date == appointment_date,
            Appointment.appointment_time == appointment_time,
            Appointment.status.notin_([AppointmentStatusEnum.CANCELLED.value, AppointmentStatusEnum.COMPLETED.value]),
        )
        if exclude_id:
            query = query.filter(Appointment.id != exclude_id)
        return query.first() is not None

    @staticmethod
    def has_patient_conflict(user_id: int, appointment_date, appointment_time, exclude_id: int | None = None) -> bool:
        """Return True if the patient already has an overlapping appointment."""
        query = Appointment.query.filter(
            Appointment.user_id == user_id,
            Appointment.appointment_date == appointment_date,
            Appointment.appointment_time == appointment_time,
            Appointment.status.notin_([AppointmentStatusEnum.CANCELLED.value, AppointmentStatusEnum.COMPLETED.value]),
        )
        if exclude_id:
            query = query.filter(Appointment.id != exclude_id)
        return query.first() is not None
