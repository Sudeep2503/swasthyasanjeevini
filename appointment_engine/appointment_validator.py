"""Validation rules for appointment booking and updates."""

from datetime import datetime, time

from appointment_engine.constants import VALID_APPOINTMENT_TYPES


class AppointmentValidator:
    """Validate appointment payloads before persistence."""

    @staticmethod
    def validate_booking_payload(payload: dict) -> dict:
        """Normalize and validate a booking payload."""
        if not payload:
            raise ValueError("Appointment payload is required")

        required_fields = ["doctor_id", "appointment_date", "appointment_time", "appointment_type"]
        missing = [field for field in required_fields if not payload.get(field)]
        if missing:
            raise ValueError(f"Missing required fields: {', '.join(missing)}")

        appointment_type = str(payload["appointment_type"]).strip()
        if appointment_type not in VALID_APPOINTMENT_TYPES:
            raise ValueError("Invalid appointment type")

        try:
            appointment_date = datetime.strptime(str(payload["appointment_date"]), "%Y-%m-%d").date()
        except ValueError as exc:
            raise ValueError("Date must be in YYYY-MM-DD format") from exc

        if appointment_date < datetime.utcnow().date():
            raise ValueError("Past dates are not allowed")

        try:
            appointment_time = datetime.strptime(str(payload["appointment_time"]), "%H:%M").time()
        except ValueError as exc:
            raise ValueError("Time must be in HH:MM format") from exc

        normalized = dict(payload)
        normalized["appointment_date"] = appointment_date
        normalized["appointment_time"] = appointment_time
        normalized["appointment_type"] = appointment_type
        normalized["notes"] = payload.get("notes") or ""
        return normalized
