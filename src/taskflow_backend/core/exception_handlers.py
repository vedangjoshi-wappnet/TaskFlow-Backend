from fastapi import HTTPException, Request
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse

from taskflow_backend.core.enums.error_code import ErrorCode
from taskflow_backend.core.enums.language import Language
from taskflow_backend.core.exceptions import AppException
from taskflow_backend.core.i18n import TranslationService
from taskflow_backend.schemas.common import ErrorDetail, ErrorResponse

translation_service = TranslationService()

def parse_accept_language(accept_language: str | None) -> Language:
    if accept_language:
        lang_code = accept_language.split(",")[0].split("-")[0].strip().lower()
        for lang in Language:
            if lang.value == lang_code:
                return lang
    return Language.EN

async def app_exception_handler(
    request: Request,
    exc: AppException,
) -> JSONResponse:
    language = parse_accept_language(request.headers.get("accept-language"))
    msg_key = exc.message or exc.code.value
    message = translation_service.translate(msg_key, language)

    response = ErrorResponse(
        message=message,
        error=ErrorDetail(code=exc.code.value, details=exc.details),
    )
    return JSONResponse(status_code=exc.status_code, content=response.model_dump())

async def generic_exception_handler(
    request: Request,
    exc: Exception,
) -> JSONResponse:
    response = ErrorResponse(
        message=getattr(exc, "message", str(exc) or "Internal server error"),
        error=ErrorDetail(
            code=ErrorCode.INTERNAL_SERVER_ERROR.value,
            details=getattr(exc, "details", None),
        ),
    )
    return JSONResponse(status_code=500, content=response.model_dump())

async def validation_exception_handler(
    request: Request,
    exc: RequestValidationError,
) -> JSONResponse:
    details = []

    for error in exc.errors():
        location = error.get("loc", [])

        field = ".".join(
            str(item)
            for item in location
            if item not in {"body", "query", "path"}
        )

        details.append(
            {
                "field": field or None,
                "message": error.get("msg"),
                "type": error.get("type"),
            }
        )

    response = ErrorResponse(
        message="Validation failed",
        error=ErrorDetail(code=ErrorCode.VALIDATION_ERROR.value, details=details),
    )
    return JSONResponse(status_code=422, content=response.model_dump())

async def http_exception_handler(
    request: Request,
    exc: HTTPException,
) -> JSONResponse:
    response = ErrorResponse(
        message=exc.detail if isinstance(exc.detail, str) else "Request failed",
        error=ErrorDetail(
            code="HTTP_ERROR",
            details=None if isinstance(exc.detail, str) else exc.detail,
        ),
    )
    return JSONResponse(status_code=exc.status_code, content=response.model_dump())
