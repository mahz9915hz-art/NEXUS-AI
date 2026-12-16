
import unittest
from unittest.mock import patch

from nexus.auth import (
    hash_password,
    verify_password,
    create_access_token,
    verify_access_token
)


class TestNexusAuth(unittest.TestCase):

    def test_password_hash(self):
        password = "NexusSecurePass123"
        hashed = hash_password(password)

        self.assertNotEqual(password, hashed)
        self.assertTrue(
            verify_password(password, hashed)
        )

    def test_wrong_password(self):
        hashed = hash_password("NexusSecurePass123")

        self.assertFalse(
            verify_password("WrongPassword123", hashed)
        )

    def test_short_password(self):
        with self.assertRaises(ValueError):
            hash_password("short")

    @patch.dict(
        "os.environ",
        {"JWT_SECRET_KEY": "NEXUS_TEST_SECRET_KEY_1234567890"}
    )
    def test_create_and_verify_token(self):
        token = create_access_token("user-123")
        payload = verify_access_token(token)

        self.assertEqual(payload["sub"], "user-123")

    @patch.dict(
        "os.environ",
        {"JWT_SECRET_KEY": "NEXUS_TEST_SECRET_KEY_1234567890"}
    )
    def test_invalid_token(self):
        payload = verify_access_token("invalid.token.value")

        self.assertIsNone(payload)


if __name__ == "__main__":
    unittest.main()
