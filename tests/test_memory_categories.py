import unittest
import tempfile
from pathlib import Path

from nexus.memory import NexusMemory


class TestMemoryCategories(unittest.TestCase):

    def setUp(self):
        self.temp_dir = tempfile.TemporaryDirectory()
        path = Path(self.temp_dir.name) / "memory.json"
        self.memory = NexusMemory(str(path))

    def tearDown(self):
        self.temp_dir.cleanup()

    def test_save_category(self):
        item = self.memory.remember(
            "Python programming",
            category="programming"
        )

        self.assertEqual(item["category"], "programming")

    def test_recall_category(self):
        self.memory.remember(
            "Python",
            category="programming"
        )
        self.memory.remember(
            "Network security",
            category="cybersecurity"
        )

        results = self.memory.recall("programming")

        self.assertEqual(len(results), 1)
        self.assertEqual(results[0]["content"], "Python")

    def test_search_category(self):
        self.memory.remember(
            "Python programming language",
            category="programming"
        )
        self.memory.remember(
            "Python security tools",
            category="cybersecurity"
        )

        results = self.memory.search(
            "Python",
            category="programming"
        )

        self.assertEqual(len(results), 1)

    def test_invalid_category(self):
        with self.assertRaises(ValueError):
            self.memory.remember(
                "Test",
                category="unknown"
            )


if __name__ == "__main__":
    unittest.main()
