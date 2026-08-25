from typing import Any, TypeVar
from taskflow_backend.schemas.common import (APIResponse, ErrorDetail)

T = TypeVar("T")

def success_response(
    message: str,
    data: T | None = None,
    meta: dict[str, Any] | None = None,
) -> APIResponse[T]:
    return APIResponse(
        success=True,
        message=message,
        data=data,
        error=None,
        meta=meta,
    )


def error_response(
    message: str,
    code: str,
    details: Any | None = None,
) -> APIResponse[None]:
    return APIResponse(
        success=False,
        message=message,
        data=None,
        error=ErrorDetail(
            code=code,
            details=details,
        ),
        meta=None,
    )