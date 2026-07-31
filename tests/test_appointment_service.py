import unittest

from services.appointment_service import AppointmentService


class AppointmentServiceTestCase(unittest.TestCase):
    def test_validate_booking_payload_rejects_past_date(self):
        service = AppointmentService()
        payload = {
            "doctor_id": 1,
            "appointment_date": "2020-01-01",
            "appointment_time": "10:30",
            "appointment_type": "Online",
            "notes": "Test",
        }

        with self.assertRaises(ValueError):
            service.validate_booking_payload(payload)

    def test_validate_booking_payload_accepts_supported_type(self):
        service = AppointmentService()
        payload = {
            "doctor_id": 1,
            "appointment_date": "2099-01-01",
            "appointment_time": "10:30",
            "appointment_type": "In Person",
            "notes": "Visit",
        }

        normalized = service.validate_booking_payload(payload)
        self.assertEqual(normalized["appointment_type"], "In Person")


if __name__ == "__main__":
    unittest.main()
