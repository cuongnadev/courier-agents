import json
import re
from typing import Any

from pydantic import ValidationError

from app.agents.base import BaseAgent
from app.agents.testcase.prompts import TestCasePromptBuilder
from app.providers.base import BaseLLMProvider
from app.providers.factory import get_llm_provider
from app.schemas.enums.agent_type import AgentType
from app.schemas.requests.testcase import GenerateTestCasesRequest, RequestWithPrompt
from app.schemas.responses.testcase import GeneratedTestCase, TestCaseGenerationResponse
from app.shared.constants import JSON_OBJECT_OR_ARRAY_PATTERN, JSON_RESPONSE_FORMAT
from app.shared.exceptions import ModelOutputError
from app.tools.registry import ToolRegistry, build_registry
from app.tools.request.body import describe_request_body, parse_request_body


class TestCaseAgent(BaseAgent[GenerateTestCasesRequest, TestCaseGenerationResponse]):
    __test__ = False
    agent_type = AgentType.TESTCASE

    def __init__(
        self,
        provider: BaseLLMProvider | None = None,
        prompt_builder: TestCasePromptBuilder | None = None,
        tool_registry: ToolRegistry | None = None,
    ) -> None:
        self.provider = provider or get_llm_provider()
        self.prompt_builder = prompt_builder or TestCasePromptBuilder()
        self.tool_registry = tool_registry or build_registry(
            describe_request_body,
            parse_request_body,
        )

    def run(self, payload: GenerateTestCasesRequest) -> TestCaseGenerationResponse:
        return self.generate(payload)

    def generate(self, payload: RequestWithPrompt) -> TestCaseGenerationResponse:
        messages = self.prompt_builder.build(payload)
        content = self.provider.generate(
            messages,
            tools=self.tool_registry.as_functions(),
            tool_registry=self.tool_registry.as_mapping(),
            response_format=JSON_RESPONSE_FORMAT,
        )
        test_cases = self._parse_test_cases(content)

        return TestCaseGenerationResponse(
            generatedTestCases=test_cases,
            testCasesCount=len(test_cases),
        )

    def _parse_test_cases(self, content: str) -> list[GeneratedTestCase]:
        data = self._load_json_object(content)

        if isinstance(data, list):
            raw_cases = data
        elif isinstance(data, dict):
            raw_cases = data.get("generatedTestCases", data.get("test_cases", []))
        else:
            raw_cases = []

        try:
            return [
                GeneratedTestCase.model_validate(test_case) for test_case in raw_cases
            ]
        except ValidationError as exc:
            raise ModelOutputError(f"Model returned invalid test cases: {exc}") from exc

    def _load_json_object(self, content: str) -> Any:
        try:
            return json.loads(content)
        except json.JSONDecodeError:
            match = re.search(JSON_OBJECT_OR_ARRAY_PATTERN, content, flags=re.DOTALL)
            if not match:
                raise ModelOutputError("Model did not return JSON.")

            try:
                return json.loads(match.group(1))
            except json.JSONDecodeError as exc:
                raise ModelOutputError("Model returned malformed JSON.") from exc


TestCaseGenerator = TestCaseAgent
