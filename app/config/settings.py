from functools import lru_cache

from pydantic_settings import (
    BaseSettings,
    SettingsConfigDict,
)

from app.schemas.enums.llm_provider import (
    LLMProviderName,
)


class Settings(BaseSettings):
    # =========================
    # App
    # =========================
    app_name: str = "Courier Agents"
    app_env: str = "development"
    app_port: int = 8081
    app_version: str = "1.0.0"

    app_description: str = "Courier Agents API"
    log_level: str = "INFO"

    # =========================
    # LLM
    # =========================
    llm_provider: LLMProviderName = (
        LLMProviderName.OLLAMA
    )

    default_model: str = (
        "gemma4:31b-cloud"
    )

    # =========================
    # Ollama
    # =========================
    ollama_mode: str = "cloud"

    # Ollama Python SDK luôn nói chuyện
    # với daemon local.
    # Daemon sẽ proxy lên Ollama Cloud.
    ollama_base_url: str = (
        "http://localhost:11434"
    )

    ollama_model: str = (
        "gemma4:31b-cloud"
    )

    ollama_timeout: int = 120

    # Không cần nếu dùng daemon local
    ollama_api_key: str | None = None

    # =========================
    # OpenAI
    # =========================
    openai_api_key: str | None = None
    openai_model: str | None = None

    # =========================
    # Gemini
    # =========================
    gemini_api_key: str | None = None
    gemini_model: str | None = None

    # =========================
    # Claude
    # =========================
    claude_api_key: str | None = None
    claude_model: str | None = None

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore",
        case_sensitive=False,
    )


@lru_cache
def get_settings() -> Settings:
    return Settings()


settings = get_settings()