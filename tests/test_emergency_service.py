import unittest

from services.emergency_service import EmergencyService


class EmergencyServiceTestCase(unittest.TestCase):
    def test_analyze_returns_critical_level_for_high_risk_signals(self):
        service = EmergencyService()
        payload = {
            "latest_analysis": {"risk_level": "critical", "predicted_condition": "Chest pain"},
            "medical_history": [{"disease": "Hypertension"}],
            "current_medications": [{"medicine_name": "Amlodipine"}],
            "allergies": [],
            "nutrition_assessment": None,
            "vital_signs": {"blood_pressure": "70/40", "fever": "41"},
            "symptoms": ["chest pain", "difficulty breathing"],
            "age": 68,
            "emergency_contacts": [{"name": "Jane", "phone": "123"}],
        }

        result = service.analyze_emergency(user_id=1, payload=payload)
        self.assertTrue(result["emergency_detected"])
        self.assertEqual(result["triage_level"], "Level 1")
        self.assertEqual(result["severity"], "Critical")


if __name__ == "__main__":
    unittest.main()
