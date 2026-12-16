import os

PROJECT_NAME = "NEXUS AI"
VERSION = "0.1.0"
LANGUAGE = "ar"

DEBUG = os.getenv("NEXUS_DEBUG", "false").lower() == "true"

CYBER_DEFENSE_ENABLED = True

DATABASE_URL = os.getenv("DATABASE_URL", "")

AI_MODEL = os.getenv("AI_MODEL", "")

LLM_API_KEY = os.getenv("LLM_API_KEY", "")
LLM_BASE_URL = os.getenv("LLM_BASE_URL", "")
LLM_MODEL = os.getenv("LLM_MODEL", "")
LLM_PROVIDER = os.getenv("LLM_PROVIDER", "")
