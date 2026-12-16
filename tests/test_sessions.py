import unittest

from nexus.sessions import NexusSessions


class TestNexusSessions(unittest.TestCase):

    def setUp(self):
        self.sessions = NexusSessions()

    def test_create_session(self):
        session_id = self.sessions.create()

        self.assertTrue(
            self.sessions.exists(session_id)
        )

    def test_sessions_are_separate(self):
        first = self.sessions.create()
        second = self.sessions.create()

        self.sessions.add_message(
            first, "user", "Hello"
        )

        self.assertEqual(
            len(self.sessions.get_messages(first)), 1
        )

        self.assertEqual(
            len(self.sessions.get_messages(second)), 0
        )

    def test_add_message(self):
        session_id = self.sessions.create()

        self.sessions.add_message(
            session_id, "user", "NEXUS AI"
        )

        messages = self.sessions.get_messages(session_id)

        self.assertEqual(
            messages[0]["content"], "NEXUS AI"
        )

    def test_invalid_session(self):
        with self.assertRaises(ValueError):
            self.sessions.add_message(
                "invalid", "user", "Hello"
            )


if __name__ == "__main__":
    unittest.main()
