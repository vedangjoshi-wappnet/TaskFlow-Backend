from typing import Any, Generic, TypeVar
from pydantic import BaseModel, ConfigDict

T = TypeVar("T")

class ErrorDetail(BaseModel):
    code: str
    details: Any | None = None

class APIResponse(BaseModel, Generic[T]):
    model_config = ConfigDict(
        from_attributes=True,
    )

    success: bool
    message: str
    data: T | None = None
    error: ErrorDetail | None = None
    meta: dict[str, Any] | None = None