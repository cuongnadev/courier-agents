import re
from typing import Any

from pydantic import BaseModel, Field, model_validator

from app.shared.constants import (
    MAX_HTTP_STATUS_CODE,
    MIN_HTTP_STATUS_CODE,
    TEST_CASE_NAME_PREFIX_PATTERN,
)


class GeneratedTestCase(BaseModel):
    name: str
    expectedStatus: int = Field(ge=MIN_HTTP_STATUS_CODE, le=MAX_HTTP_STATUS_CODE)
    body: dict[str, Any] = Field(default_factory=dict)
    isPositiveCase: bool

    @model_validator(mode="after")
    def normalize_name(self) -> "GeneratedTestCase":
        self.name = re.sub(
            TEST_CASE_NAME_PREFIX_PATTERN,
            "",
            self.name,
            flags=re.IGNORECASE,
        )
        return self


class TestCaseGenerationResponse(BaseModel):
    __test__ = False
    generatedTestCases: list[GeneratedTestCase]
    testCasesCount: int
