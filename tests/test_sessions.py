
import unittest

from nexus.sessions import NexusSessions


class TestNexusSessions(unittest.TestCase):

    def setUp(self):
        self.sessions = NexusSessions()

    def test_create_session(self):
        session_id = self.sessions.create("user1")

        self.assertTrue(
            self.sessions.exists(session_id, "user1")
        )

    def test_sessions_are_separate(self):
        first = self.sessions.create("user1")
        second = self.sessions.create("user1")

        self.sessions.add_message(
            first, "user1", "user", "Hello"
        )

        self.assertEqual(
            len(self.sessions.get_messages(first, "user1")), 1
        )

        self.assertEqual(
            len(self.sessions.get_messages(second, "user1")), 0
        )

    def test_add_message(self):
        session_id = self.sessions.create("user1")

        self.sessions.add_message(
            session_id, "user1", "user", "NEXUS AI"
        )

        messages = self.sessions.get_messages(
            session_id, "user1"
        )

        self.assertEqual(
            messages[0]["content"], "NEXUS AI"
        )

    def test_invalid_session(self):
        with self.assertRaises(ValueError):
            self.sessions.add_message(
                "invalid", "user1", "user", "Hello"
            )

    def test_session_owner(self):
        session_id = self.sessions.create("user1")

        self.assertFalse(
            self.sessions.exists(session_id, "user2")
        )

        self.assertEqual(
            self.sessions.get_messages(session_id, "user2"), []
        )

    def test_invalid_role(self):
        session_id = self.sessions.create("user1")

        with self.assertRaises(ValueError):
            self.sessions.add_message(
                session_id, "user1", "admin", "Hello"
            )


if __name__ == "__main__":
    unittest.main()
