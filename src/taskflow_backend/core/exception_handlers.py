from fastapi import Request
from fastapi.responses import JSONResponse
from taskflow_backend.core.enums.error_code import ErrorCode
from taskflow_backend.core.exceptions import AppException
from fastapi.exceptions import RequestValidationError
from fastapi import HTTPException

async def app_exception_handler(
    request: Request,
    exc: AppException,
) -> JSONResponse:
    return JSONResponse(
        status_code = exc.status_code,
        content={
            "success": False,
            "message": exc.message or exc.code.value,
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
        status_code = 500,
        content={
            "success": False,
            "message": exc.message,
            "data": None,
            "error": {
                "code": ErrorCode.INTERNAL_SERVER_ERROR.value,
                "details": exc.details,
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
        status_code = 422,
        content = {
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