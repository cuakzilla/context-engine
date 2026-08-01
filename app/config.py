"""Configuration via environment variables."""

from __future__ import annotations

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", extra="ignore")

    # LLM backend. Default "fake" so the service runs and is testable with no key;
    # set to "anthropic" or "openai" (with a key) to generate real content.
    llm_backend: str = "fake"  # fake | anthropic | openai
    llm_model: str = ""  # empty -> backend default
    temperature: float = 0.7

    # Where brand configs and prompt templates live.
    brands_dir: str = "brands"
    prompts_dir: str = "prompts"

    # Credentials (placeholders in .env.example; never in git).
    anthropic_api_key: str = ""
    openai_api_key: str = ""


def get_settings() -> Settings:
    return Settings()
