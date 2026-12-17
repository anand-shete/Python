from functools import lru_cache

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    PORT: int = 3000
    JWT_SECRET: str = ""

    model_config = SettingsConfigDict(
        # name of environment variable file
        env_file=".env",
        # ignore .env file if its empty and use default values above
        env_ignore_empty=True,
        # prefix to use before each variable name
        env_prefix="",
        # ignore extra variables if not in class
        extra="ignore",
    )


settings = Settings()


@lru_cache
def get_settings() -> Settings:
    return settings
