from dotenv import load_dotenv
import os

load_dotenv()


class Config:

    PROVIDER = os.getenv(
        "PROVIDER",
        "auto"
    )

    GEMINI_API_KEY = os.getenv(
        "GEMINI_API_KEY"
    )

    ANTHROPIC_API_KEY = os.getenv(
        "ANTHROPIC_API_KEY"
    )

    CACHE_DIR = "cache"

    GEMINI_MODEL = (
        "gemini-2.5-flash"
    )

    CLAUDE_MODEL = (
        "claude-sonnet-4-20250514"
    )