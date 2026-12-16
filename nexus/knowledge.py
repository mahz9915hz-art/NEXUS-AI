
import json
from pathlib import Path
from datetime import datetime, timezone


class NexusKnowledge:

    def __init__(self, file_path="knowledge.json"):
        self.file_path = Path(file_path)
        self.documents = self.load()

    def load(self):
        if not self.file_path.exists():
            return []

        try:
            return json.loads(
                self.file_path.read_text(encoding="utf-8")
            )
        except (json.JSONDecodeError, OSError):
            return []

    def add_document(self, title, content, source):
        document = {
            "title": title,
            "content": content,
            "source": source,
            "added_at": datetime.now(
                timezone.utc
            ).isoformat()
        }

        self.documents.append(document)
        self.save()

        return document

    def search(self, keyword):
        keyword = keyword.casefold()

        return [
            document
            for document in self.documents
            if keyword in document["title"].casefold()
            or keyword in document["content"].casefold()
        ]

    def save(self):
        self.file_path.write_text(
            json.dumps(
                self.documents,
                ensure_ascii=False,
                indent=2
            ),
            encoding="utf-8"
        )
