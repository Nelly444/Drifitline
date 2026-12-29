from functools import lru_cache

from pydantic_settings import BaseSettings, SettingsConfigDict


#Reads settings from environment variables or the .env file
class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", extra="ignore")

    DATABASE_URL: str
    PLAID_CLIENT_ID: str = ""
    PLAID_SECRET: str = ""
    PLAID_ENV: str = "sandbox"
    JWT_SECRET: str
    ENCRYPTION_KEY: str
    FRONTEND_ORIGIN: str = "http://localhost:5173"


#Cached so the settings only load once
@lru_cache
def get_settings() -> Settings:
    return Settings()
