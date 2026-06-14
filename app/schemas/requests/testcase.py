from pydantic import BaseModel

from app.schemas.dto.request import RequestData


class GenerateTestCasesRequest(BaseModel):
    request: RequestData
    prompt: str


RequestWithPrompt = GenerateTestCasesRequest
