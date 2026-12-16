
import secrets
from datetime import datetime, timezone


class NexusSessions:

    def __init__(self):
        self.sessions = {}

    def create(self, user_id):
        if not user_id:
            raise ValueError("User ID is required")

        session_id = secrets.token_urlsafe(32)

        self.sessions[session_id] = {
            "user_id": str(user_id),
            "created_at": datetime.now(
                timezone.utc
            ).isoformat(),
            "messages": []
        }

        return session_id

    def exists(self, session_id, user_id):
        session = self.sessions.get(session_id)

        return (
            session is not None
            and session["user_id"] == str(user_id)
        )

    def add_message(
        self, session_id, user_id, role, content
    ):
        if not self.exists(session_id, user_id):
            raise ValueError("Session not found")

        if role not in ("user", "assistant"):
            raise ValueError("Invalid message role")

        if not isinstance(content, str):
            raise ValueError("Invalid message content")

        self.sessions[session_id]["messages"].append({
            "role": role,
            "content": content
        })

    def get_messages(self, session_id, user_id, limit=10):
        if not self.exists(session_id, user_id):
            return []

        return self.sessions[session_id]["messages"][-limit:]
