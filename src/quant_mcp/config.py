from pydantic_settings import BaseSettings, SettingsConfigDict
from functools import lru_cache

class Settings(BaseSettings):
    quant_mcp_api_key: str
    database_url: str = "sqlite+aiosqlite:///data/quant_mcp.db"
    port: int = 8000
    host: str = "0.0.0.0"
    otel_service_name: str = "quant-mcp"
    
    model_config = SettingsConfigDict(env_file=".env", env_file_encoding="utf-8", extra="ignore")

@lru_cache
def get_settings() -> Settings:
    return Settings()  # type: ignore[call-arg]
