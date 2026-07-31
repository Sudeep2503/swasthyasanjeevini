import unittest

from app import create_app
from config import TestingConfig


class PlatformExperienceTestCase(unittest.TestCase):
    def setUp(self):
        self.app = create_app(config_class=TestingConfig)
        self.client = self.app.test_client()

    def test_health_endpoint_reports_runtime_status(self):
        response = self.client.get("/health")
        self.assertEqual(response.status_code, 200)
        data = response.get_json()
        self.assertEqual(data["status"], "ok")
        self.assertIn("components", data)

    def test_error_responses_include_request_id(self):
        response = self.client.post(
            "/api/v1/auth/login",
            json={"email": "invalid"},
        )
        self.assertEqual(response.status_code, 400)
        data = response.get_json()
        self.assertIn("request_id", data)
        self.assertFalse(data["success"])


if __name__ == "__main__":
    unittest.main()
