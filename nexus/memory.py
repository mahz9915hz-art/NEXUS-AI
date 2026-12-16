
import json
from pathlib import Path
from datetime import datetime, timezone


class NexusMemory:

    CATEGORIES = [
        "general",
        "science",
        "programming",
        "cybersecurity",
        "history",
        "technology"
    ]

    def __init__(self, file_path="nexus_memory.json"):
        self.file_path = Path(file_path)
        self.data = self.load()

    def load(self):
        if not self.file_path.exists():
            return []

        try:
            data = json.loads(
                self.file_path.read_text(encoding="utf-8")
            )

            return data if isinstance(data, list) else []

        except (json.JSONDecodeError, OSError):
            return []

    def save(self):
        self.file_path.parent.mkdir(
            parents=True,
            exist_ok=True
        )

        self.file_path.write_text(
            json.dumps(
                self.data,
                ensure_ascii=False,
                indent=2
            ),
            encoding="utf-8"
        )

    def remember(self, content, category="general"):
        if not isinstance(content, str) or not content.strip():
            raise ValueError("Memory content cannot be empty")

        if category not in self.CATEGORIES:
            raise ValueError("Invalid memory category")

        item = {
            "content": content.strip(),
            "category": category,
            "created_at": datetime.now(
                timezone.utc
            ).isoformat()
        }

        self.data.append(item)
        self.save()

        return item

    def recall(self, category=None):
        if category is None:
            return self.data

        if category not in self.CATEGORIES:
            return []

        return [
            item for item in self.data
            if item.get("category", "general") == category
        ]

    def search(self, keyword, category=None):
        if not isinstance(keyword, str) or not keyword.strip():
            return []

        keyword = keyword.casefold()

        documents = self.recall(category)

        return [
            item for item in documents
            if keyword in item.get("content", "").casefold()
        ]
