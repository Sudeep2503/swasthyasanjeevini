import unittest

from services.health_memory_service import HealthMemoryService


class HealthMemoryServiceTestCase(unittest.TestCase):
    def test_build_summary_handles_missing_data(self):
        service = HealthMemoryService()
        summary = service.build_summary(user_id=1, medical_histories=[], medications=[], allergies=[], vaccinations=[], lab_reports=[], nutrition_assessments=[], latest_analysis=None, latest_appointment=None)

        self.assertIn("No known allergies", summary)
        self.assertIn("No current medications", summary)


if __name__ == "__main__":
    unittest.main()
