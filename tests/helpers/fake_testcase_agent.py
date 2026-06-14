from app.agents.base import BaseAgent
from app.schemas.enums.agent_type import AgentType
from app.schemas.requests.testcase import GenerateTestCasesRequest
from app.schemas.responses.testcase import TestCaseGenerationResponse


class FakeTestCaseAgent(
    BaseAgent[
        GenerateTestCasesRequest,
        TestCaseGenerationResponse
    ]
):
    agent_type = AgentType.TESTCASE

    def run(
        self,
        payload: GenerateTestCasesRequest,
    ) -> TestCaseGenerationResponse:
        return TestCaseGenerationResponse(
            generatedTestCases=[],
            testCasesCount=0,
        )