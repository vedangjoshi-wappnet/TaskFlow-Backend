from typing import Any, TypeVar

from taskflow_backend.core.enums.language import Language
from taskflow_backend.core.enums.success_code import SuccessCode
from taskflow_backend.core.i18n import TranslationService
from taskflow_backend.schemas.common import ErrorDetail, ErrorResponse, SuccessResponse

T = TypeVar("T")

translation_service = TranslationService()

def success_response(
    code: SuccessCode,
    data: T | None = None,
    meta: dict[str, Any] | None = None,
    language: Language = Language.EN,
) -> SuccessResponse[T]:
    return SuccessResponse(
        message=translation_service.translate(code.value, language),
        data=data,
        meta=meta,
    )


def error_response(
    message: str,
    code: str,
    details: Any | None = None,
) -> ErrorResponse:
    return ErrorResponse(
        message=message,
        error=ErrorDetail(code=code, details=details),
    )
