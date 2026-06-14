from app.agents.testcase.runner import process_testcase_request
from app.schemas.requests.testcase import RequestWithPrompt
from app.schemas.responses.testcase import TestCaseGenerationResponse


def process_request(payload: RequestWithPrompt) -> TestCaseGenerationResponse:
    """
    Generate API test cases from the incoming request and user's prompt.
    """
    return process_testcase_request(payload)
