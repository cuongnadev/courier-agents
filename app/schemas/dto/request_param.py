from pydantic import BaseModel


class RequestParam(BaseModel):
    id: str
    key: str
    value: str
    enabled: bool = True
