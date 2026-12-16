import unittest
from fastapi.testclient import TestClient

from nexus.api import app


class TestNexusAPI(unittest.TestCase):

    @classmethod
    def setUpClass(cls):
        cls.client = TestClient(app)

    def test_home(self):
        response = self.client.get("/")
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json()["name"], "NEXUS AI")

    def test_health(self):
        response = self.client.get("/health")
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json()["status"], "healthy")

    def test_cyber_status(self):
        response = self.client.get("/cyber/status")
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json()["status"], "ready")

    def test_analyze_log(self):
        response = self.client.post(
            "/cyber/analyze-log",
            json={"log_text": "Failed login detected"}
        )
        self.assertEqual(response.status_code, 200)
        self.assertTrue(response.json()["suspicious"])


if __name__ == "__main__":
    unittest.main()
