from fastapi import APIRouter, BackgroundTasks, Depends, status

from taskflow_backend.api.dependencies import get_language, get_user_service
from taskflow_backend.core.enums.language import Language
from taskflow_backend.core.enums.success_code import SuccessCode
from taskflow_backend.schemas.common import SuccessResponse
from taskflow_backend.schemas.requests.auth.login import LoginRequest
from taskflow_backend.schemas.requests.auth.register import UserRegistrationRequest
from taskflow_backend.schemas.responses.auth import LoginResponse, UserResponse
from taskflow_backend.services.user_service import UserService
from taskflow_backend.utils.response import success_response


router = APIRouter(
    prefix="/auth",
    tags=["Authentication"],
)

@router.post(
    "/register",
    response_model=SuccessResponse[UserResponse],
    status_code=status.HTTP_201_CREATED,
    summary="Register a new user",
    description=(
        "Registers a new user account with validated user details "
        "and hashed password."
    ),
)
async def register_user(
    payload: UserRegistrationRequest,
    background_tasks: BackgroundTasks,
    user_service: UserService = Depends(get_user_service),
    language: Language = Depends(get_language),
) -> SuccessResponse[UserResponse]:
    user = await user_service.register(payload, background_tasks)

    user_data = UserResponse.model_validate(user)

    return success_response(
        code=SuccessCode.USER_REGISTERED_SUCCESS,
        data=user_data,
        language=language,
    )


@router.post(
    "/login",
    response_model=SuccessResponse[LoginResponse],
    status_code=status.HTTP_200_OK,
    summary="Login user",
    description="Authenticates a user and returns authentication tokens.",
)
async def login_user(
    payload: LoginRequest,
    user_service: UserService = Depends(get_user_service),
    language: Language = Depends(get_language),
) -> SuccessResponse[LoginResponse]:
    login_data = await user_service.login(payload)

    return success_response(
        code=SuccessCode.USER_LOGIN_SUCCESS,
        data=login_data,
        language=language,
    )
