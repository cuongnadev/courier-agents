from abc import ABC, abstractmethod
from typing import Generic, TypeVar

from app.schemas.enums.agent_type import AgentType


RequestT = TypeVar("RequestT")
ResponseT = TypeVar("ResponseT")


class BaseAgent(ABC, Generic[RequestT, ResponseT]):
    agent_type: AgentType

    @abstractmethod
    def run(self, payload: RequestT) -> ResponseT:
        raise NotImplementedError
