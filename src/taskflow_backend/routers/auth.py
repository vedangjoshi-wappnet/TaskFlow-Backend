from fastapi import APIRouter, Depends, Header, status

from taskflow_backend.api.dependencies import get_user_service
from taskflow_backend.core.enums.language import Language
from taskflow_backend.core.enums.success_code import SuccessCode
from taskflow_backend.core.i18n import TranslationService
from taskflow_backend.schemas.common import APIResponse
from taskflow_backend.schemas.requests.auth.login import LoginRequest
from taskflow_backend.schemas.requests.auth.register import UserRegistrationRequest
from taskflow_backend.schemas.responses.auth import LoginResponse, UserResponse
from taskflow_backend.services.user_service import UserService
from taskflow_backend.utils.response import success_response


router = APIRouter(
    prefix="/auth",
    tags=["Authentication"],
)

translation_service = TranslationService()


def get_language(
    accept_language: str | None = Header(default=None),
) -> Language:
    """
    Resolve the user's preferred language from the Accept-Language header.

    Falls back to English when:
    - The header is missing.
    - The provided language is not supported.
    """

    if not accept_language:
        return Language.EN

    language_code = (
        accept_language
        .split(",")[0]
        .split("-")[0]
        .strip()
        .lower()
    )

    return next(
        (
            language
            for language in Language
            if language.value == language_code
        ),
        Language.EN,
    )


@router.post(
    "/register",
    response_model=APIResponse[UserResponse],
    status_code=status.HTTP_201_CREATED,
    summary="Register a new user",
    description=(
        "Registers a new user account with validated user details "
        "and hashed password."
    ),
)
async def register_user(
    payload: UserRegistrationRequest,
    user_service: UserService = Depends(get_user_service),
    language: Language = Depends(get_language),
) -> APIResponse[UserResponse]:
    user = await user_service.register(payload)

    message = translation_service.translate(
        SuccessCode.USER_REGISTERED_SUCCESS,
        language,
    )

    user_data = UserResponse.model_validate(user)

    return success_response(
        message=message,
        data=user_data,
    )


@router.post(
    "/login",
    response_model=APIResponse[LoginResponse],
    status_code=status.HTTP_200_OK,
    summary="Login user",
    description="Authenticates a user and returns authentication tokens.",
)
async def login_user(
    payload: LoginRequest,
    user_service: UserService = Depends(get_user_service),
    language: Language = Depends(get_language),
) -> APIResponse[LoginResponse]:
    login_data = await user_service.login(payload)

    message = translation_service.translate(
        SuccessCode.USER_LOGIN_SUCCESS,
        language,
    )

    return success_response(
        message=message,
        data=login_data,
    )