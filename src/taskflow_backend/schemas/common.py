from typing import Any, Generic, Literal, TypeAlias, TypeVar

from pydantic import BaseModel, ConfigDict

T = TypeVar("T")

class ErrorDetail(BaseModel):
    code: str
    details: Any | None = None


class SuccessResponse(BaseModel, Generic[T]):
    """Standard envelope returned by successful API endpoints."""

    model_config = ConfigDict(from_attributes=True)

    success: Literal[True] = True
    message: str
    data: T | None = None
    error: None = None
    meta: dict[str, Any] | None = None


class ErrorResponse(BaseModel):
    """Standard envelope returned by API error handlers."""

    success: Literal[False] = False
    message: str
    data: None = None
    error: ErrorDetail
    meta: dict[str, Any] | None = None


# Existing imports continue to work. Prefer SuccessResponse in new code so each
# endpoint's OpenAPI schema states that its success value is always true.
APIResponse: TypeAlias = SuccessResponse[T]
