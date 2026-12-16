
import json
from pathlib import Path
from datetime import datetime, timezone


class NexusMemory:

    def __init__(self, file_path="nexus_memory.json"):
        self.file_path = Path(file_path)
        self.data = self.load()

    def load(self):
        if self.file_path.exists():
            try:
                data = json.loads(
                    self.file_path.read_text(encoding="utf-8")
                )

                if isinstance(data, list):
                    return data

                return []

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
        if not isinstance(content, str) or not content.strip():
            raise ValueError("Memory content cannot be empty")

        item = {
            "content": content.strip(),
            "created_at": datetime.now(
                timezone.utc
            ).isoformat()
        }

        self.data.append(item)
        self.save()

        return item

    def recall(self):
        return self.data

    def search(self, keyword):
        if not isinstance(keyword, str) or not keyword.strip():
            return []

        keyword = keyword.casefold()

        return [
            item for item in self.data
            if keyword in item.get("content", "").casefold()
        ]
