"""Настройки из переменных окружения и файла .env."""

from functools import lru_cache

from pydantic import SecretStr
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore",
        hide_input_in_errors=True,
    )

    base_url: str = "https://demowebshop.tricentis.com"
    user_email: SecretStr | None = None
    user_password: SecretStr | None = None
    headless: bool = True
    timeout: int = 15


@lru_cache
def get_settings() -> Settings:
    return Settings()
