from app.providers.base import (
    BaseLLMProvider,
    ChatMessage,
    ToolHandlerMap,
)


class FakeProvider(BaseLLMProvider):
    def __init__(self, content: str = ""):
        self.content = content
        self.calls = []

    def generate(
        self,
        messages: list[ChatMessage],
        *,
        tools=None,
        tool_registry: ToolHandlerMap | None = None,
        response_format: str | None = None,
    ) -> str:
        self.calls.append(
            {
                "messages": messages,
                "tools": tools,
                "tool_registry": tool_registry,
                "response_format": response_format,
            }
        )

        return self.content