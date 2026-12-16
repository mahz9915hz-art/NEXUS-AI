import os

PROJECT_NAME = "NEXUS AI"
VERSION = "0.1.0"
LANGUAGE = "ar"

DEBUG = os.getenv("NEXUS_DEBUG", "false").lower() == "true"

CYBER_DEFENSE_ENABLED = True

DATABASE_URL = os.getenv("DATABASE_URL", "")

AI_MODEL = os.getenv("AI_MODEL", "")
