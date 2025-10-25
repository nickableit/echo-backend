from pydantic_settings import BaseSettings, SettingsConfigDict
from typing import List

class Settings(BaseSettings):
    APP_ENV: str = "development"
    API_TITLE: str = "Echo API"
    API_VERSION: str = "0.1.0"

    # Comma-separated list in env; parsed into list here
    CORS_ORIGINS: str = "http://localhost:3000"

    UVICORN_HOST: str = "0.0.0.0"
    UVICORN_PORT: int = 8000

    UPLOAD_DIR: str = "uploads"
    MAX_UPLOAD_MB: int = 50

    model_config = SettingsConfigDict(env_file=".env", env_file_encoding="utf-8")

    @property
    def cors_origins_list(self) -> List[str]:
        raw = (self.CORS_ORIGINS or "").strip()
        return [o.strip() for o in raw.split(",") if o.strip()]

settings = Settings()
