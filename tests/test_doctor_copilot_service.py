import unittest

from services.doctor_copilot_service import DoctorCopilotService


class DoctorCopilotServiceTestCase(unittest.TestCase):
    def test_generate_brief_returns_expected_fields(self):
        service = DoctorCopilotService()
        payload = {
            "appointment_id": 1,
            "latest_analysis": {"risk_level": "high", "predicted_condition": "Chest pain", "ai_explanation": "Needs review"},
            "medical_history": [{"disease": "Hypertension"}],
            "current_medications": [{"medicine_name": "Amlodipine"}],
            "allergies": [{"allergy_name": "Penicillin"}],
            "vaccinations": [{"vaccine_name": "COVID-19"}],
            "nutrition_assessment": {"nutrition_status": "needs_improvement"},
            "health_score": 72,
            "emergency_history": [{"severity": "high"}],
            "health_timeline": [{"event_title": "Analysis"}],
        }

        result = service.generate_brief(user_id=1, payload=payload)
        self.assertTrue(result["future_pdf_ready"])
        self.assertTrue(result["future_qr_ready"])
        self.assertIn("Chest pain", result["chief_complaint"])


if __name__ == "__main__":
    unittest.main()
