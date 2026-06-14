from collections.abc import Callable
from typing import Any

from app.providers.base import BaseLLMProvider, ChatMessage, ToolHandlerMap
from app.shared.exceptions import ProviderFeatureNotSupported


class GeminiProvider(BaseLLMProvider):
    def __init__(self, api_key: str | None, model: str | None) -> None:
        self.api_key = api_key
        self.model = model

    def generate(
        self,
        messages: list[ChatMessage],
        *,
        tools: list[Callable[..., Any]] | None = None,
        tool_registry: ToolHandlerMap | None = None,
        response_format: str | None = None,
    ) -> str:
        raise ProviderFeatureNotSupported("Gemini provider is not implemented yet.")
