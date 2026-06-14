from app.agents.base import BaseAgent
from app.agents.testcase.generator import TestCaseAgent
from app.config.settings import Settings, get_settings
from app.providers.factory import get_llm_provider
from app.schemas.enums.agent_type import AgentType
from app.shared.exceptions import AgentNotFoundError


class AgentRegistry:
    def __init__(self) -> None:
        self._agents: dict[AgentType, BaseAgent] = {}

    def register(self, agent: BaseAgent) -> BaseAgent:
        self._agents[agent.agent_type] = agent
        return agent

    def get(self, agent_type: AgentType) -> BaseAgent:
        try:
            return self._agents[agent_type]
        except KeyError as exc:
            raise AgentNotFoundError(f"Agent is not registered: {agent_type.value}") from exc


def build_default_agent_registry(settings: Settings | None = None) -> AgentRegistry:
    resolved = settings or get_settings()
    provider = get_llm_provider(resolved)

    registry = AgentRegistry()
    registry.register(TestCaseAgent(provider=provider))
    return registry
