from functools import lru_cache

from fastapi import APIRouter, Depends, HTTPException, status

from app.orchestrators.agent_manager import AgentManager
from app.schemas.requests.testcase import GenerateTestCasesRequest
from app.schemas.responses.testcase import TestCaseGenerationResponse
from app.shared.constants import TESTCASE_API_PREFIX
from app.shared.exceptions import CourierAgentsError


router = APIRouter(prefix=TESTCASE_API_PREFIX, tags=["testcases"])


@lru_cache
def get_agent_manager() -> AgentManager:
    return AgentManager()


@router.get("/greeting")
def get_greeting() -> dict[str, str]:
    return {"message": "Hello from FastAPI!"}


@router.post("/generate", response_model=TestCaseGenerationResponse)
def generate_test_cases(
    payload: GenerateTestCasesRequest,
    manager: AgentManager = Depends(get_agent_manager),
) -> TestCaseGenerationResponse:
    try:
        return manager.generate_test_cases(payload)
    except CourierAgentsError as exc:
        raise HTTPException(
            status_code=status.HTTP_502_BAD_GATEWAY,
            detail=str(exc),
        ) from exc
