import unittest

from services.health_passport_service import HealthPassportService


class HealthPassportServiceTestCase(unittest.TestCase):
    def test_generate_and_validate_passport(self):
        service = HealthPassportService()
        payload = {
            "appointment_id": 9,
            "patient_profile": {"name": "Ava"},
            "latest_analysis": {"risk_level": "moderate", "predicted_condition": "Fatigue", "ai_explanation": "Needs review"},
            "health_score": 81,
            "medical_history_summary": "Hypertension",
            "current_medications": [{"medicine_name": "Metformin"}],
            "known_allergies": [{"allergy_name": "Peanut"}],
            "nutrition_summary": "Needs more hydration",
            "recent_appointments": [{"date": "2026-07-31"}],
            "emergency_information": {"contact": "911"},
            "doctor_copilot_summary": "Monitor and review",
        }

        generated = service.generate_passport(user_id=1, payload=payload)
        self.assertTrue(generated["passport_id"] is not None or generated.get("token"))
        self.assertIn("token", generated)

        validation = service.validate_passport(generated["token"])
        self.assertTrue(validation["valid"])
        self.assertEqual(validation["passport"]["version"], "1.0")


if __name__ == "__main__":
    unittest.main()
