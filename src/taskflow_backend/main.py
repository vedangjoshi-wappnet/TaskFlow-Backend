from fastapi import FastAPI, HTTPException
from fastapi.exceptions import RequestValidationError

from taskflow_backend.core.exception_handlers import (
    app_exception_handler,
    generic_exception_handler,
    http_exception_handler,
    validation_exception_handler,
)
from taskflow_backend.core.exceptions import AppException
from taskflow_backend.core.enums.success_code import SuccessCode
from taskflow_backend.routers import auth_router, task_router
from taskflow_backend.schemas.common import SuccessResponse
from taskflow_backend.utils.response import success_response

app = FastAPI(
    title="TaskFlow Backend",
    version="1.0.0",
    description="Backend API service for TaskFlow project.",
)

# Register exception handlers
app.add_exception_handler(AppException, app_exception_handler)
app.add_exception_handler(RequestValidationError, validation_exception_handler)
app.add_exception_handler(HTTPException, http_exception_handler)
app.add_exception_handler(Exception, generic_exception_handler)

# Include routers
app.include_router(auth_router, prefix="/api/v1")
app.include_router(task_router, prefix="/api/v1")

@app.get("/", tags=["Health"], response_model=SuccessResponse[dict[str, str]])
async def root() -> SuccessResponse[dict[str, str]]:
    return success_response(
        code=SuccessCode.SERVICE_RUNNING,
        data={"service": "TaskFlow API"},
    )
