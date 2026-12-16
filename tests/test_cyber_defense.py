
import unittest

from nexus.cyber_defense import CyberDefense


class TestCyberDefense(unittest.TestCase):

    def setUp(self):
        self.cyber = CyberDefense()

    def test_status(self):
        result = self.cyber.status()
        self.assertEqual(result["status"], "ready")

    def test_detect_suspicious_log(self):
        result = self.cyber.analyze_log(
            "Failed login detected"
        )
        self.assertTrue(result["suspicious"])

    def test_normal_log(self):
        result = self.cyber.analyze_log(
            "User logged in successfully"
        )
        self.assertFalse(result["suspicious"])


if __name__ == "__main__":
    unittest.main()
  
