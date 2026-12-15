"""
Application Configuration
AI Receptionist Platform
"""

from functools import lru_cache
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):

    # --------------------------------------------------
    # APPLICATION
    # --------------------------------------------------

    APP_NAME: str = "AI Receptionist"
    APP_ENV: str = "development"

    HOST: str = "127.0.0.1"
    PORT: int = 8000

    LOG_LEVEL: str = "info"

    # --------------------------------------------------
    # SECURITY
    # --------------------------------------------------

    SECRET_KEY: str = "change-this-in-production"

    # --------------------------------------------------
    # TWILIO
    # --------------------------------------------------

    TWILIO_ACCOUNT_SID: str = ""
    TWILIO_AUTH_TOKEN: str = ""
    TWILIO_PHONE_NUMBER: str = ""

    # --------------------------------------------------
    # ELEVENLABS
    # --------------------------------------------------

    ELEVENLABS_API_KEY: str = ""
    ELEVENLABS_VOICE_ID: str = ""

    # --------------------------------------------------
    # OPENAI
    # --------------------------------------------------

    OPENAI_API_KEY: str = ""

    # --------------------------------------------------
    # DATABASE
    # --------------------------------------------------

    DATABASE_URL: str = "sqlite:///storage/database.db"

    # --------------------------------------------------
    # STORAGE
    # --------------------------------------------------

    AUDIO_STORAGE_PATH: str = "audio"

    # --------------------------------------------------
    # MODEL CONFIG
    # --------------------------------------------------

    model_config = SettingsConfigDict(
        env_file=".env",
        case_sensitive=False,
        extra="ignore",
    )


# --------------------------------------------------
# CACHED SETTINGS
# --------------------------------------------------

@lru_cache
def get_settings() -> Settings:
    return Settings()


settings = get_settings()