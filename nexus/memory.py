
import json
from pathlib import Path


class NexusMemory:

    def __init__(self, file_path="nexus_memory.json"):
        self.file_path = Path(file_path)
        self.data = self.load()

    def load(self):
        if self.file_path.exists():
            try:
                return json.loads(
                    self.file_path.read_text(encoding="utf-8")
                )
            except (json.JSONDecodeError, OSError):
                return []

        return []

    def save(self):
        self.file_path.write_text(
            json.dumps(
                self.data,
                ensure_ascii=False,
                indent=2
            ),
            encoding="utf-8"
        )

    def remember(self, content):
        item = {
            "content": content
        }

        self.data.append(item)
        self.save()

    def recall(self):
        return self.data
      
