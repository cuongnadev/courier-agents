from app.config.settings import (
    Settings,
    get_settings,
)
from app.providers.base import (
    BaseLLMProvider,
)
from app.providers.claude.client import (
    ClaudeProvider,
)
from app.providers.gemini.client import (
    GeminiProvider,
)
from app.providers.ollama.client import (
    OllamaProvider,
)
from app.providers.openai.client import (
    OpenAIProvider,
)
from app.schemas.enums.llm_provider import (
    LLMProviderName,
)


def get_llm_provider(
    settings: Settings | None = None,
) -> BaseLLMProvider:
    resolved = (
        settings
        or get_settings()
    )

    provider = (
        resolved.llm_provider
    )

    if (
        provider
        == LLMProviderName.OLLAMA
    ):
        return OllamaProvider(
            model=resolved.ollama_model,
        )

    if (
        provider
        == LLMProviderName.OPENAI
    ):
        return OpenAIProvider(
            api_key=resolved.openai_api_key,
            model=resolved.openai_model,
        )

    if (
        provider
        == LLMProviderName.GEMINI
    ):
        return GeminiProvider(
            api_key=resolved.gemini_api_key,
            model=resolved.gemini_model,
        )

    if (
        provider
        == LLMProviderName.CLAUDE
    ):
        return ClaudeProvider(
            api_key=resolved.claude_api_key,
            model=resolved.claude_model,
        )

    raise ValueError(
        f"Unsupported provider: {provider}"
    )