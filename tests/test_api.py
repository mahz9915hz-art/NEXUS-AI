import unittest
from unittest.mock import patch, AsyncMock

from fastapi.testclient import TestClient
from nexus.api import app


class TestNexusAPI(unittest.TestCase):

    def setUp(self):
        self.client = TestClient(app)

    def test_health(self):
        response = self.client.get("/health")
        self.assertEqual(response.status_code, 200)

    def test_session_requires_authentication(self):
        response = self.client.post("/sessions")
        self.assertEqual(response.status_code, 401)

    def test_chat_requires_authentication(self):
        response = self.client.post(
            "/chat",
            json={
                "question": "Hello",
                "session_id": "invalid"
            }
        )
        self.assertEqual(response.status_code, 401)


if __name__ == "__main__":
    unittest.main()
