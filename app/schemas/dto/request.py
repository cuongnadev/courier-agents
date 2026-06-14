from datetime import UTC, datetime
from typing import Optional

from pydantic import AliasChoices, BaseModel, ConfigDict, Field, model_validator

from app.schemas.dto.request_param import RequestParam
from app.schemas.enums.http_method import HttpMethod


class RequestData(BaseModel):
    model_config = ConfigDict(populate_by_name=True)

    id: Optional[str] = None
    collection_id: Optional[str] = None
    name: str
    description: str = ""
    method: HttpMethod
    uri: str

    headers: list[RequestParam] = Field(default_factory=list)
    path_params: list[RequestParam] = Field(default_factory=list)
    query_params: list[RequestParam] = Field(default_factory=list)
    body_params: list[RequestParam] = Field(default_factory=list)

    raw_body: str = Field(
        default="",
        validation_alias=AliasChoices("raw_body", "body_raw"),
        serialization_alias="raw_body",
    )
    created_at: datetime = Field(default_factory=lambda: datetime.now(UTC))
    updated_at: datetime = Field(default_factory=lambda: datetime.now(UTC))

    @model_validator(mode="after")
    def validate_dates(self) -> "RequestData":
        if _as_utc(self.updated_at) < _as_utc(self.created_at):
            raise ValueError("updated_at cannot be before created_at")

        return self

    def __str__(self) -> str:
        return (
            "Request("
            f"id={self.id}, "
            f"name={self.name}, "
            f"method={self.method.value}, "
            f"uri={self.uri}, "
            f"headers={len(self.headers)}, "
            f"path_params={len(self.path_params)}, "
            f"query_params={len(self.query_params)}, "
            f"body_params={len(self.body_params)}"
            ")"
        )


def _as_utc(value: datetime) -> datetime:
    if value.tzinfo is None:
        return value.replace(tzinfo=UTC)

    return value.astimezone(UTC)
