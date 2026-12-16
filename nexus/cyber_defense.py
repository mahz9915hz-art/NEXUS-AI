from datetime import datetime


class CyberDefense:

    def __init__(self):
        self.name = "NEXUS Cyber Defense"
        self.version = "0.1.0"

    def status(self):
        return {
            "module": self.name,
            "version": self.version,
            "status": "ready",
            "time": datetime.utcnow().isoformat()
        }

    def analyze_log(self, log_text):
        suspicious_words = [
            "failed login",
            "unauthorized",
            "access denied",
            "authentication failure"
        ]

        findings = [
            word for word in suspicious_words
            if word in log_text.lower()
        ]

        return {
            "suspicious": bool(findings),
            "findings": findings
        }
      
