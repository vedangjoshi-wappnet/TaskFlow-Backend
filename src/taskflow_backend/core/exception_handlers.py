from fastapi import HTTPException, Request
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse

from taskflow_backend.core.enums.error_code import ErrorCode
from taskflow_backend.core.enums.language import Language
from taskflow_backend.core.exceptions import AppException
from taskflow_backend.core.i18n import TranslationService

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

    return JSONResponse(
        status_code=exc.status_code,
        content={
            "success": False,
            "message": message,
            "data": None,
            "error": {
                "code": exc.code.value,
                "details": exc.details,
            },
            "meta": None,
        },
    )

async def generic_exception_handler(
    request: Request,
    exc: Exception,
) -> JSONResponse:
    return JSONResponse(
        status_code=500,
        content={
            "success": False,
            "message": getattr(exc, "message", str(exc) or "Internal server error"),
            "data": None,
            "error": {
                "code": ErrorCode.INTERNAL_SERVER_ERROR.value,
                "details": getattr(exc, "details", None),
            },
            "meta": None,
        },
    )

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

    return JSONResponse(
        status_code=422,
        content={
            "success": False,
            "message": "Validation failed",
            "data": None,
            "error": {
                "code": ErrorCode.VALIDATION_ERROR.value,
                "details": details,
            },
            "meta": None,
        },
    )

async def http_exception_handler(
    request: Request,
    exc: HTTPException,
) -> JSONResponse:
    return JSONResponse(
        status_code=exc.status_code,
        content={
            "success": False,
            "message": (
                exc.detail
                if isinstance(exc.detail, str)
                else "Request failed"
            ),
            "data": None,
            "error": {
                "code": "HTTP_ERROR",
                "details": (
                    None
                    if isinstance(exc.detail, str)
                    else exc.detail
                ),
            },
            "meta": None,
        },
    )