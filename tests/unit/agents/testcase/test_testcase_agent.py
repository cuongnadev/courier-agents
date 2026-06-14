from app.agents.testcase.generator import TestCaseAgent
from app.shared.constants import JSON_RESPONSE_FORMAT

from tests.helpers.fake_provider import FakeProvider


class TestTestCaseAgent:
    def test_generate_parses_response(
        self,
        login_request,
    ):
        provider = FakeProvider(
            """
            {
                "generatedTestCases": [
                    {
                        "name": "Positive Case - valid login",
                        "expectedStatus": 200,
                        "body": {
                            "email": "user@example.com"
                        },
                        "isPositiveCase": true
                    }
                ]
            }
            """
        )

        agent = TestCaseAgent(provider)

        response = agent.generate(login_request)

        assert response.testCasesCount == 1
        assert (
            response.generatedTestCases[0].name
            == "valid login"
        )

        assert (
            provider.calls[0]["response_format"]
            == JSON_RESPONSE_FORMAT
        )

        assert provider.calls[0]["tools"]

        assert (
            "parse_request_body"
            in provider.calls[0]["tool_registry"]
        )