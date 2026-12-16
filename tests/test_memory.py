
import unittest
import tempfile
from pathlib import Path

from nexus.memory import NexusMemory


class TestNexusMemory(unittest.TestCase):

    def setUp(self):
        self.temp_dir = tempfile.TemporaryDirectory()
        self.file_path = Path(self.temp_dir.name) / "memory.json"
        self.memory = NexusMemory(str(self.file_path))

    def tearDown(self):
        self.temp_dir.cleanup()

    def test_remember(self):
        item = self.memory.remember("NEXUS AI project")

        self.assertEqual(item["content"], "NEXUS AI project")
        self.assertIn("created_at", item)

    def test_recall(self):
        self.memory.remember("Python")
        self.memory.remember("Artificial Intelligence")

        self.assertEqual(len(self.memory.recall()), 2)

    def test_search(self):
        self.memory.remember("Python programming")
        self.memory.remember("Electrical engineering")

        results = self.memory.search("python")

        self.assertEqual(len(results), 1)
        self.assertEqual(results[0]["content"], "Python programming")

    def test_empty_memory(self):
        with self.assertRaises(ValueError):
            self.memory.remember("")

    def test_load_saved_memory(self):
        self.memory.remember("NEXUS knowledge")

        new_memory = NexusMemory(str(self.file_path))

        self.assertEqual(len(new_memory.recall()), 1)


if __name__ == "__main__":
    unittest.main()
