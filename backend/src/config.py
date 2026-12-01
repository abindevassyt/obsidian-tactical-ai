from pathlib import Path
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_file=str(Path(__file__).resolve().parents[2] / ".env"),
        env_file_encoding="utf-8",
        extra="ignore",
    )

    app_name: str = "Football Intelligence & Commercial Strategy AI"
    environment: str = "development"
    api_port: int = 8010

    database_url: str = "sqlite+aiosqlite:///./football_intel.db"
    redis_url: str = "redis://localhost:6380/0"

    s3_endpoint_url: str = "http://localhost:9000"
    s3_access_key: str = "minioadmin"
    s3_secret_key: str = "minioadmin"
    s3_bucket: str = "football-intelligence"

    gemini_api_key: str = ""
    api_football_key: str = ""
    sportmonks_key: str = ""
    football_data_key: str = ""
    tavily_api_key: str = ""
    brave_search_key: str = ""


settings = Settings()
