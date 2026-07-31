import unittest

from services.doctor_recommendation_service import DoctorRecommendationService


class DoctorRecommendationServiceTestCase(unittest.TestCase):
    def test_service_returns_structured_payload(self):
        service = DoctorRecommendationService()
        payload = service.build_response_payload(
            user_id=1,
            analysis_id=42,
            specialization="Cardiologist",
            recommendations=[
                {
                    "doctor_id": 1,
                    "name": "Dr. Jane Doe",
                    "specialization": "Cardiologist",
                    "hospital": "MedCare",
                    "rating": 4.8,
                    "years_of_experience": 15,
                    "consultation_fee": 1000,
                    "city": "Lagos",
                    "state": "Lagos",
                    "availability": "Available today",
                    "score": 92,
                    "explanation": "Highly relevant specialist.",
                }
            ],
        )

        self.assertEqual(payload["analysis_id"], 42)
        self.assertEqual(payload["requested_specialization"], "Cardiologist")
        self.assertEqual(payload["recommendations"][0]["score"], 92)
        self.assertEqual(payload["recommendations"][0]["name"], "Dr. Jane Doe")


if __name__ == "__main__":
    unittest.main()
