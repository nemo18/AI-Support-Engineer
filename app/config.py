from dataclasses import dataclass
import os


@dataclass(frozen=True, slots=True)
class Settings:
    app_name: str = os.getenv("AI_SUPPORT_APP_NAME", "AI Support Engineer Assistant")
    environment: str = os.getenv("AI_SUPPORT_ENVIRONMENT", "development")
    log_level: str = os.getenv("AI_SUPPORT_LOG_LEVEL", "INFO")
    knowledge_base_path: str = os.getenv("AI_SUPPORT_KNOWLEDGE_BASE_PATH", "app/data/runbooks.json")


settings = Settings()
