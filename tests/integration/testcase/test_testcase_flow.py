from app.agents.registry import AgentRegistry
from app.orchestrators.agent_manager import (
    AgentManager,
)
from app.agents.testcase.generator import (
    TestCaseAgent,
)

from tests.helpers.fake_provider import (
    FakeProvider,
)


def test_login_flow(
    login_request,
):
    provider = FakeProvider(
        """
        {
            "generatedTestCases":[
                {
                    "name":
                        "Positive Case - valid login",
                    "expectedStatus":200,
                    "body":{
                        "email":
                            "user@example.com"
                    },
                    "isPositiveCase":true
                }
            ]
        }
        """
    )

    registry = AgentRegistry()

    registry.register(
        TestCaseAgent(provider)
    )

    manager = AgentManager(
        registry=registry,
    )

    response = manager.generate_test_cases(
        login_request,
    )

    assert response.testCasesCount == 1
    assert (
        response.generatedTestCases[0]
        .name
        == "valid login"
    )