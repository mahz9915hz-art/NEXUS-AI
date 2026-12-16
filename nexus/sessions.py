import secrets
from datetime import datetime, timezone


class NexusSessions:

    def __init__(self):
        self.sessions = {}

    def create(self):
        session_id = secrets.token_urlsafe(32)

        self.sessions[session_id] = {
            "created_at": datetime.now(
                timezone.utc
            ).isoformat(),
            "messages": []
        }

        return session_id

    def exists(self, session_id):
        return session_id in self.sessions

    def add_message(self, session_id, role, content):
        if not self.exists(session_id):
            raise ValueError("Session not found")

        if role not in ("user", "assistant"):
            raise ValueError("Invalid message role")

        self.sessions[session_id]["messages"].append({
            "role": role,
            "content": content
        })

    def get_messages(self, session_id, limit=10):
        if not self.exists(session_id):
            return []

        return self.sessions[session_id]["messages"][-limit:]
