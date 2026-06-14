from abc import ABC, abstractmethod
from collections.abc import Callable, Iterable, Mapping
from typing import Any

from app.shared.exceptions import ProviderFeatureNotSupported


ChatMessage = dict[str, Any]
ToolHandlerMap = Mapping[str, Callable[..., Any]]


class BaseLLMProvider(ABC):
    @abstractmethod
    def generate(
        self,
        messages: list[ChatMessage],
        *,
        tools: list[Callable[..., Any]] | None = None,
        tool_registry: ToolHandlerMap | None = None,
        response_format: str | None = None,
    ) -> str:
        raise NotImplementedError

    def stream(
        self,
        messages: list[ChatMessage],
        *,
        tools: list[Callable[..., Any]] | None = None,
        tool_registry: ToolHandlerMap | None = None,
        response_format: str | None = None,
    ) -> Iterable[str]:
        raise ProviderFeatureNotSupported(
            f"{self.__class__.__name__} does not support streaming yet."
        )

    def embeddings(self, text: str) -> list[float]:
        raise ProviderFeatureNotSupported(
            f"{self.__class__.__name__} does not support embeddings yet."
        )
