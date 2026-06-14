import json
from pathlib import Path
from typing import Any

from app.providers.base import ChatMessage
from app.schemas.requests.testcase import GenerateTestCasesRequest
from app.shared.constants import TEST_CASE_JSON_EXAMPLE


DEFAULT_SYSTEM_PROMPT_PATH = (
    Path(__file__).resolve().parents[3] / "prompts" / "testcase" / "system.md"
)


class TestCasePromptBuilder:
    def __init__(self, system_prompt_path: Path | None = None) -> None:
        self.system_prompt_path = system_prompt_path or DEFAULT_SYSTEM_PROMPT_PATH

    def build(self, payload: GenerateTestCasesRequest) -> list[ChatMessage]:
        request_context = payload.request.model_dump(mode="json", by_alias=True)

        return [
            {
                "role": "system",
                "content": self._system_prompt(),
            },
            {
                "role": "user",
                "content": json.dumps(
                    {
                        "request": request_context,
                        "user_prompt": payload.prompt,
                    }
                ),
            },
        ]

    def _system_prompt(self) -> str:
        return self.system_prompt_path.read_text(encoding="utf-8").format(
            json_schema_example=TEST_CASE_JSON_EXAMPLE
        )


def build_testcase_messages(payload: GenerateTestCasesRequest) -> list[dict[str, Any]]:
    return TestCasePromptBuilder().build(payload)
