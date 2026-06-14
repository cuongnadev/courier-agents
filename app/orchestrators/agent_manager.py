from app.agents.registry import AgentRegistry, build_default_agent_registry
from app.schemas.enums.agent_type import AgentType
from app.schemas.requests.testcase import GenerateTestCasesRequest
from app.schemas.responses.testcase import TestCaseGenerationResponse


class AgentManager:
    def __init__(self, registry: AgentRegistry | None = None) -> None:
        self.registry = registry or build_default_agent_registry()

    def generate_test_cases(
        self,
        payload: GenerateTestCasesRequest,
    ) -> TestCaseGenerationResponse:
        agent = self.registry.get(AgentType.TESTCASE)
        return agent.run(payload)
