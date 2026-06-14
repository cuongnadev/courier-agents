from collections.abc import Callable
from typing import Any

from app.shared.exceptions import ToolNotFoundError


ToolHandler = Callable[..., Any]


class ToolRegistry:
    def __init__(self) -> None:
        self._handlers: dict[str, ToolHandler] = {}

    def register(self, handler: ToolHandler, name: str | None = None) -> ToolHandler:
        tool_name = name or handler.__name__
        self._handlers[tool_name] = handler
        return handler

    def get(self, name: str) -> ToolHandler:
        try:
            return self._handlers[name]
        except KeyError as exc:
            raise ToolNotFoundError(f"Unknown tool requested by model: {name}") from exc

    def as_functions(self) -> list[ToolHandler]:
        return list(self._handlers.values())

    def as_mapping(self) -> dict[str, ToolHandler]:
        return dict(self._handlers)


def build_registry(*handlers: ToolHandler) -> ToolRegistry:
    registry = ToolRegistry()
    for handler in handlers:
        registry.register(handler)
    return registry
