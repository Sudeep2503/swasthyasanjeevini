"""Blueprint routes for appointment booking, updates, history, and slot availability."""

from flask import Blueprint, request
from flask_jwt_extended import get_jwt_identity, jwt_required

from services.appointment_service import AppointmentService
from utils.response import error_response, success_response

appointment_bp = Blueprint("appointments", __name__)


@appointment_bp.post("/book")
@jwt_required()
def book_appointment():
    """Book a new appointment for the authenticated user."""
    user_id = int(get_jwt_identity())
    payload = request.get_json(silent=True) or {}

    try:
        result = AppointmentService().book_appointment(user_id, payload)
        appointment = result["appointment"]
        return success_response(
            "Appointment booked successfully",
            data={
                "appointment_id": appointment.id,
                "status": appointment.status.value if hasattr(appointment.status, "value") else appointment.status,
                "priority_level": result["priority_level"],
                "notification": result["notification"],
            },
            status=201,
        )
    except ValueError as exc:
        return error_response(str(exc), status=400)
    except Exception as exc:  # pragma: no cover - defensive fallback
        return error_response("Unable to book appointment", status=500)


@appointment_bp.put("/reschedule/<int:appointment_id>")
@jwt_required()
def reschedule_appointment(appointment_id):
    """Reschedule an existing appointment."""
    payload = request.get_json(silent=True) or {}
    try:
        appointment = AppointmentService().reschedule_appointment(appointment_id, payload)
        return success_response(
            "Appointment rescheduled successfully",
            data={"appointment_id": appointment.id, "status": appointment.status.value if hasattr(appointment.status, "value") else appointment.status},
            status=200,
        )
    except ValueError as exc:
        return error_response(str(exc), status=400)
    except Exception as exc:  # pragma: no cover - defensive fallback
        return error_response("Unable to reschedule appointment", status=500)


@appointment_bp.put("/cancel/<int:appointment_id>")
@jwt_required()
def cancel_appointment(appointment_id):
    """Cancel an existing appointment."""
    payload = request.get_json(silent=True) or {}
    try:
        appointment = AppointmentService().cancel_appointment(
            appointment_id=appointment_id,
            reason=payload.get("reason", "No reason provided"),
            cancelled_by=payload.get("cancelled_by", "patient"),
        )
        return success_response(
            "Appointment cancelled successfully",
            data={"appointment_id": appointment.id, "status": appointment.status.value if hasattr(appointment.status, "value") else appointment.status},
            status=200,
        )
    except ValueError as exc:
        return error_response(str(exc), status=400)
    except Exception as exc:  # pragma: no cover - defensive fallback
        return error_response("Unable to cancel appointment", status=500)


@appointment_bp.get("/history")
@jwt_required()
def appointment_history():
    """Return historical appointments for the authenticated user."""
    user_id = int(get_jwt_identity())
    appointments = AppointmentService().get_history(user_id)
    return success_response("Appointment history retrieved", data=[serialize_appointment(item) for item in appointments], status=200)


@appointment_bp.get("/upcoming")
@jwt_required()
def upcoming_appointments():
    """Return upcoming appointments for the authenticated user."""
    user_id = int(get_jwt_identity())
    appointments = AppointmentService().get_upcoming(user_id)
    return success_response("Upcoming appointments retrieved", data=[serialize_appointment(item) for item in appointments], status=200)


@appointment_bp.get("/<int:appointment_id>")
@jwt_required()
def get_appointment(appointment_id):
    """Return a single appointment by id."""
    appointment = AppointmentService().get_appointment(appointment_id)
    if not appointment:
        return error_response("Appointment not found", status=404)
    return success_response("Appointment retrieved", data=serialize_appointment(appointment), status=200)


@appointment_bp.get("/available-slots/<int:doctor_id>")
@jwt_required()
def available_slots(doctor_id):
    """Return available time slots for a doctor on the given date."""
    appointment_date = request.args.get("date")
    if not appointment_date:
        return error_response("Date query parameter is required", status=400)

    try:
        parsed_date = datetime.strptime(appointment_date, "%Y-%m-%d").date()
    except ValueError:
        return error_response("Date must be in YYYY-MM-DD format", status=400)

    slots = AppointmentService().get_available_slots(doctor_id, parsed_date)
    return success_response("Available slots retrieved", data={"doctor_id": doctor_id, "date": appointment_date, "slots": slots}, status=200)


def serialize_appointment(appointment) -> dict:
    """Serialize an appointment to a JSON-friendly dictionary."""
    return {
        "id": appointment.id,
        "doctor_id": appointment.doctor_id,
        "appointment_date": str(appointment.appointment_date),
        "appointment_time": str(appointment.appointment_time),
        "appointment_type": appointment.appointment_type.value if hasattr(appointment.appointment_type, "value") else appointment.appointment_type,
        "priority_level": appointment.priority_level.value if hasattr(appointment.priority_level, "value") else appointment.priority_level,
        "status": appointment.status.value if hasattr(appointment.status, "value") else appointment.status,
        "notes": appointment.notes,
    }
