"""
Central configuration file.
All settings (DB, Redis, Celery, external API) are read from environment
variables (via a .env file). This satisfies the assignment requirement:
"Store application configuration in a separate configuration file."
"""

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    # Database
    DATABASE_URL: str = "sqlite:///./weather.db"

    # Redis
    REDIS_URL: str = "redis://localhost:6379/0"

    # Celery
    CELERY_BROKER_URL: str = "redis://localhost:6379/0"
    CELERY_RESULT_BACKEND: str = "redis://localhost:6379/1"

    # Open-Meteo public weather API (no key required)
    OPEN_METEO_BASE_URL: str = "https://api.open-meteo.com/v1/forecast"

    # How often the Celery beat scheduler should trigger the fetch task
    WEATHER_FETCH_INTERVAL_SECONDS: int = 60

    model_config = SettingsConfigDict(env_file=".env", env_file_encoding="utf-8")


# Single shared settings instance, imported everywhere else in the app
settings = Settings()
