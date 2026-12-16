
import json
import re
import tempfile
from pathlib import Path
from threading import RLock
from datetime import datetime, timezone

from nexus.auth import hash_password, verify_password


class NexusUsers:

    def __init__(self, file_path="users.json"):
        self.file_path = Path(file_path)
        self.lock = RLock()
        self.users = self.load()

    def load(self):
        if not self.file_path.exists():
            return {}

        try:
            data = json.loads(
                self.file_path.read_text(encoding="utf-8")
            )
            return data if isinstance(data, dict) else {}
        except (json.JSONDecodeError, OSError):
            return {}

    def save(self):
        self.file_path.parent.mkdir(
            parents=True,
            exist_ok=True
        )

        content = json.dumps(
            self.users,
            ensure_ascii=False,
            indent=2
        )

        temp_path = None

        try:
            with tempfile.NamedTemporaryFile(
                mode="w",
                encoding="utf-8",
                dir=self.file_path.parent,
                delete=False
            ) as file:
                temp_path = Path(file.name)
                file.write(content)

            temp_path.replace(self.file_path)

        finally:
            if temp_path and temp_path.exists():
                temp_path.unlink()

    def register(self, username, password):
        if not isinstance(username, str):
            raise ValueError("Invalid username")

        username = username.strip().lower()

        if not re.fullmatch(r"[a-z0-9_]{3,30}", username):
            raise ValueError("Username must be 3-30 characters")

        if not isinstance(password, str) or len(password) < 12:
            raise ValueError("Password must contain at least 12 characters")

        with self.lock:
            if username in self.users:
                raise ValueError("Username already exists")

            user = {
                "id": username,
                "username": username,
                "password_hash": hash_password(password),
                "created_at": datetime.now(
                    timezone.utc
                ).isoformat()
            }

            self.users[username] = user
            self.save()

            return {
                "id": user["id"],
                "username": user["username"],
                "created_at": user["created_at"]
            }

    def authenticate(self, username, password):
        if not isinstance(username, str):
            return None

        if not isinstance(password, str):
            return None

        username = username.strip().lower()

        with self.lock:
            user = self.users.get(username)

            if not user:
                return None

            if not verify_password(
                password,
                user["password_hash"]
            ):
                return None

            return {
                "id": user["id"],
                "username": user["username"]
            }

    def get_user(self, user_id):
        with self.lock:
            for user in self.users.values():
                if user["id"] == user_id:
                    return {
                        "id": user["id"],
                        "username": user["username"]
                    }

        return None
