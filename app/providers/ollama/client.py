import json
from collections.abc import Callable
from collections.abc import Iterable
from collections.abc import Mapping
from typing import Any

from ollama import Client

from app.config.settings import settings
from app.providers.base import (
    BaseLLMProvider,
    ChatMessage,
    ToolHandlerMap,
)
from app.shared.constants import JSON_RESPONSE_FORMAT
from app.shared.exceptions import (
    ProviderError,
    ToolNotFoundError,
)


class OllamaProvider(BaseLLMProvider):
    def __init__(
        self,
        model: str | None = None,
    ) -> None:
        self.model = model or settings.ollama_model

        headers: dict[str, str] = {}

        if settings.ollama_api_key:
            headers["Authorization"] = (
                f"Bearer {settings.ollama_api_key}"
            )

        self.client = Client(
            host=settings.ollama_base_url,
            headers=headers,
            timeout=settings.ollama_timeout,
        )

    def generate(
        self,
        messages: list[ChatMessage],
        *,
        tools: list[Callable[..., Any]] | None = None,
        tool_registry: ToolHandlerMap | None = None,
        response_format: str | None = None,
    ) -> str:
        working_messages = [
            dict(message)
            for message in messages
        ]

        response = self.client.chat(
            model=self.model,
            messages=working_messages,
            tools=tools,
        )

        message = self._extract_message(response)

        tool_calls = (
            message.get("tool_calls")
            or []
        )

        if not tool_calls:
            if response_format:
                working_messages.append(message)

                return self._final_chat(
                    working_messages,
                    response_format,
                )

            return message.get(
                "content",
                "",
            )

        working_messages.append(message)

        for tool_call in tool_calls:
            function_name = (
                tool_call["function"]["name"]
            )

            function_args = (
                self._coerce_arguments(
                    tool_call["function"].get(
                        "arguments",
                        {},
                    )
                )
            )

            if tool_registry is None:
                raise ProviderError(
                    "Tool registry is required."
                )

            try:
                function_to_call = (
                    tool_registry[
                        function_name
                    ]
                )

            except KeyError as exc:
                raise ToolNotFoundError(
                    f"Unknown tool: {function_name}"
                ) from exc

            function_result = (
                function_to_call(
                    **function_args
                )
            )

            working_messages.append(
                {
                    "role": "tool",
                    "name": function_name,
                    "content": json.dumps(
                        function_result
                    ),
                }
            )

        return self._final_chat(
            working_messages,
            response_format
            or JSON_RESPONSE_FORMAT,
        )

    def stream(
        self,
        messages: list[ChatMessage],
        *,
        tools: list[Callable[..., Any]]
        | None = None,
        tool_registry: ToolHandlerMap
        | None = None,
        response_format: str | None = None,
    ) -> Iterable[str]:
        stream = self.client.chat(
            model=self.model,
            messages=messages,
            tools=tools,
            format=response_format,
            stream=True,
        )

        for chunk in stream:
            message = self._extract_message(
                chunk
            )

            content = message.get(
                "content"
            )

            if content:
                yield content

    def embeddings(
        self,
        text: str,
    ) -> list[float]:
        response = (
            self.client.embeddings(
                model=self.model,
                prompt=text,
            )
        )

        if isinstance(
            response,
            Mapping,
        ):
            return response.get(
                "embedding",
                [],
            )

        return getattr(
            response,
            "embedding",
            [],
        )

    def _extract_message(
        self,
        response: Any,
    ) -> dict[str, Any]:
        if isinstance(
            response,
            Mapping,
        ):
            message = response[
                "message"
            ]

        else:
            message = response.message

        if isinstance(
            message,
            Mapping,
        ):
            return dict(message)

        if hasattr(
            message,
            "model_dump",
        ):
            return message.model_dump()

        return dict(message)

    def _coerce_arguments(
        self,
        arguments: Any,
    ) -> dict[str, Any]:
        if isinstance(
            arguments,
            dict,
        ):
            return arguments

        if isinstance(
            arguments,
            str,
        ):
            try:
                parsed = json.loads(
                    arguments
                )

            except json.JSONDecodeError as exc:
                raise ProviderError(
                    f"Invalid tool arguments: {arguments}"
                ) from exc

            if isinstance(
                parsed,
                dict,
            ):
                return parsed

        raise ProviderError(
            "Tool arguments must be an object."
        )

    def _final_chat(
        self,
        messages: list[ChatMessage],
        response_format: str,
    ) -> str:
        response = self.client.chat(
            model=self.model,
            messages=messages,
            format=response_format,
        )

        message = (
            self._extract_message(
                response
            )
        )

        return message.get(
            "content",
            "",
        )


class OllamaToolAgent:
    def __init__(
        self,
        tools: list[
            Callable[..., Any]
        ],
        available_functions: dict[
            str,
            Callable[..., Any],
        ],
        model: str | None = None,
    ) -> None:
        self.provider = (
            OllamaProvider(
                model=model,
            )
        )

        self.tools = tools

        self.available_functions = (
            available_functions
        )

    def chat(
        self,
        messages: list[
            dict[str, Any]
        ],
    ) -> str:
        return (
            self.provider.generate(
                messages,
                tools=self.tools,
                tool_registry=self.available_functions,
                response_format=JSON_RESPONSE_FORMAT,
            )
        )