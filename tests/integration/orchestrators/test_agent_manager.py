from app.agents.registry import AgentRegistry
from app.orchestrators.agent_manager import AgentManager

from tests.helpers.fake_testcase_agent import (
    FakeTestCaseAgent,
)


class TestAgentManager:
    def test_generate_test_cases_uses_registered_agent(
        self,
        login_request,
    ):
        registry = AgentRegistry()

        registry.register(
            FakeTestCaseAgent()
        )

        manager = AgentManager(
            registry=registry,
        )

        response = manager.generate_test_cases(
            login_request,
        )

        assert response.testCasesCount == 0