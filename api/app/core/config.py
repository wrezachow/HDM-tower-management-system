from pydantic_settings import BaseSettings
from typing import List


class Settings(BaseSettings):
    """Application settings loaded from environment variables"""

    # Database
    DATABASE_URL: str = "postgresql://user:password@localhost:5432/hdm_tower"

    # JWT
    JWT_SECRET_KEY: str = "your-secret-key-here-change-this"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 1440  # 24 hours

    # App Settings
    DEBUG: bool = True
    ENVIRONMENT: str = "development"

    # CORS
    ALLOWED_ORIGINS: List[str] = ["http://localhost:3000", "http://localhost:8000"]

    class Config:
        env_file = ".env"
        case_sensitive = True


settings = Settings()
