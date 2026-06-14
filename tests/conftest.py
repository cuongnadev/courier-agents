import pytest

from app.schemas.dto.request import RequestData
from app.schemas.enums.http_method import HttpMethod
from app.schemas.requests.testcase import (
    GenerateTestCasesRequest,
)


@pytest.fixture
def login_request():
    return GenerateTestCasesRequest(
        request=RequestData(
            name="Login",
            method=HttpMethod.POST,
            uri="/login",
            raw_body='{"email":"user@example.com"}',
        ),
        prompt="Generate login cases",
    )