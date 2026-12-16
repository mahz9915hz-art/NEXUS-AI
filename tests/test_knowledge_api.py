import unittest
from fastapi.testclient import TestClient
from nexus.api import app, get_current_user


class TestKnowledgeAPI(unittest.TestCase):

    
    def setUp(self):
        self.client = TestClient(app)
        app.dependency_overrides[get_current_user] = lambda: {
            "id": "test-user",
            "username": "test-user"
        }

    def tearDown(self):
       app.dependency_overrides.clear()
        
    def test_add_knowledge(self):
        response = self.client.post(
            "/knowledge/add",
            json={
                "title": "Test Document",
                "content": "NEXUS AI knowledge test",
                "source": "Unit Test"
            }
        )

        self.assertEqual(response.status_code, 200)
        self.assertEqual(
            response.json()["title"],
            "Test Document"
        )

    def test_search_knowledge(self):
        self.client.post(
            "/knowledge/add",
            json={
                "title": "Python Guide",
                "content": "Python is a programming language",
                "source": "Unit Test"
            }
        )

        response = self.client.post(
            "/knowledge/search",
            json={"keyword": "Python"}
        )

        self.assertEqual(response.status_code, 200)
        self.assertGreater(response.json()["count"], 0)

    def test_empty_search(self):
        response = self.client.post(
            "/knowledge/search",
            json={"keyword": ""}
        )

        self.assertEqual(response.status_code, 400)


if __name__ == "__main__":
    unittest.main()
