from app.agents.testcase.generator import TestCaseAgent
from app.schemas.requests.testcase import GenerateTestCasesRequest
from app.schemas.responses.testcase import TestCaseGenerationResponse


def process_testcase_request(
    payload: GenerateTestCasesRequest,
    agent: TestCaseAgent | None = None,
) -> TestCaseGenerationResponse:
    resolved_agent = agent or TestCaseAgent()
    return resolved_agent.run(payload)
