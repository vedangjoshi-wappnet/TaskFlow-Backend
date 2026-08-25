from typing import Any
from taskflow_backend.core.enums.error_code import ErrorCode

class AppException(Exception):
    def __init__(
        self,
        code: ErrorCode,
        status_code: int,
        message: str | None = None,
        details: Any | None = None,
    ) -> None:
        self.code = code
        self.status_code = status_code
        self.message = message
        self.details = details

        super().__init__(message or code.value)


class BadRequestException(AppException):
    def __init__(
        self,
        code: ErrorCode = ErrorCode.BAD_REQUEST,
        message: str | None = None,
        details: Any | None = None,
    ) -> None:
        super().__init__(
            code = code,
            status_code = 400,
            message = message,
            details = details,
        )


class UnauthorizedException(AppException):
    def __init__(
        self,
        code: ErrorCode = ErrorCode.UNAUTHORIZED,
        message: str | None = None,
        details: Any | None = None,
    ) -> None:
        super().__init__(
            code = code,
            status_code = 401,
            message = message,
            details = details,
        )


class ForbiddenException(AppException):
    def __init__(
        self,
        code: ErrorCode = ErrorCode.FORBIDDEN,
        message: str | None = None,
        details: Any | None = None,
    ) -> None:
        super().__init__(
            code = code,
            status_code = 403,
            message = message,
            details = details,
        )


class NotFoundException(AppException):
    def __init__(
        self,
        code: ErrorCode = ErrorCode.RESOURCE_NOT_FOUND,
        message: str | None = None,
        details: Any | None = None,
    ) -> None:
        super().__init__(
            code = code,
            status_code = 404,
            message = message,
            details = details,
        )


class ConflictException(AppException):
    def __init__(
        self,
        code: ErrorCode = ErrorCode.RESOURCE_CONFLICT,
        message: str | None = None,
        details: Any | None = None,
    ) -> None:
        super().__init__(
            code = code,
            status_code = 409,
            message = message,
            details = details,
        )