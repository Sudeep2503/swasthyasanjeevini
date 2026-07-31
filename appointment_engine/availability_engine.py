"""Generate available appointment slots for a doctor."""

from datetime import datetime, time, timedelta

from appointment_engine.constants import BREAK_END_HOUR, BREAK_START_HOUR, DEFAULT_APPOINTMENT_DURATION_MINUTES, WORK_END_HOUR, WORK_START_HOUR
from models.appointment import Appointment
from models.enums import AppointmentStatusEnum


class AvailabilityEngine:
    """Build a simple availability schedule for a doctor based on working hours and bookings."""

    @staticmethod
    def generate_slots(doctor_id: int, appointment_date) -> list[dict]:
        """Generate available slots for the provided doctor and date."""
        slots: list[dict] = []
        current_time = time(WORK_START_HOUR, 0)
        end_time = time(WORK_END_HOUR, 0)
        while current_time < end_time:
            if BREAK_START_HOUR <= current_time.hour < BREAK_END_HOUR:
                current_time = time(BREAK_END_HOUR, 0)
                continue

            slot_time = current_time
            slots.append({"time": slot_time.strftime("%H:%M")})
            current_time = (datetime.combine(datetime.today().date(), current_time) + timedelta(minutes=DEFAULT_APPOINTMENT_DURATION_MINUTES)).time()

        booked = Appointment.query.filter(
            Appointment.doctor_id == doctor_id,
            Appointment.appointment_date == appointment_date,
            Appointment.status.notin_([AppointmentStatusEnum.CANCELLED.value, AppointmentStatusEnum.COMPLETED.value]),
        ).all()

        booked_times = {item.appointment_time.strftime("%H:%M") for item in booked}
        available = [{"time": item["time"]} for item in slots if item["time"] not in booked_times]
        return available
