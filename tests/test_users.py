
import unittest
import tempfile
from pathlib import Path

from nexus.users import NexusUsers


class TestNexusUsers(unittest.TestCase):

    def setUp(self):
        self.temp_dir = tempfile.TemporaryDirectory()
        path = Path(self.temp_dir.name) / "users.json"
        self.users = NexusUsers(str(path))

    def tearDown(self):
        self.temp_dir.cleanup()

    def test_register_user(self):
        user = self.users.register(
            "nexus_user",
            "NexusSecurePass123"
        )

        self.assertEqual(user["username"], "nexus_user")

    def test_duplicate_username(self):
        self.users.register(
            "nexus_user",
            "NexusSecurePass123"
        )

        with self.assertRaises(ValueError):
            self.users.register(
                "nexus_user",
                "AnotherSecurePass123"
            )

    def test_short_password(self):
        with self.assertRaises(ValueError):
            self.users.register("nexus_user", "short")

    def test_successful_login(self):
        self.users.register(
            "nexus_user",
            "NexusSecurePass123"
        )

        user = self.users.authenticate(
            "nexus_user",
            "NexusSecurePass123"
        )

        self.assertIsNotNone(user)

    def test_wrong_password(self):
        self.users.register(
            "nexus_user",
            "NexusSecurePass123"
        )

        user = self.users.authenticate(
            "nexus_user",
            "WrongPassword123"
        )

        self.assertIsNone(user)

    def test_load_saved_user(self):
        self.users.register(
            "nexus_user",
            "NexusSecurePass123"
        )

        new_users = NexusUsers(
            str(self.users.file_path)
        )

        self.assertIsNotNone(
            new_users.authenticate(
                "nexus_user",
                "NexusSecurePass123"
            )
        )


if __name__ == "__main__":
    unittest.main()
