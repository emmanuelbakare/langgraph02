import os
from dataclasses import dataclass
from dotenv import load_dotenv

@dataclass(frozen=True)
class Settings:
    model: str
    max_revision: int 
    min_review_score: int
    timeout: float 


def load_settings() -> Settings:
    if not os.getenv("OPENAI_API_KEY"):
        raise RuntimeError("OPENAI_API_KEY not configured")

    settings = Settings(
        model = os.getenv("OPENAI_API_KEY", "gpt-4.1-mini"),
        max_revision= int(os.getenv("MAX_REVISIONS","2")),
        min_review_score = int(os.getenv("MIN_REVIEW_SCORE", "8")),
        timeout = 3.0
    )

    if not settings.model:
        raise ValueError("OPENAI Model cannot be empty")

    if settings.max_revision < 0:
        raise ValueError("MAX_REVISION cannot be empty")

    if not 1 <= settings.min_review_score <= 10:
        raise ValueError("MIN_REVIEW_SCORE must be between 1 and 10")

    return settings