from fastapi import BackgroundTasks

from taskflow_backend.schemas.responses.auth import UserResponse
from taskflow_backend.core.security import create_refresh_token
from taskflow_backend.core.security import create_access_token
from taskflow_backend.core.exceptions import BadRequestException
from taskflow_backend.core.security import verify_password
from taskflow_backend.core.exceptions import NotFoundException
from taskflow_backend.schemas.requests.auth.login import LoginRequest
from taskflow_backend.core.enums.error_code import ErrorCode
from taskflow_backend.core.enums.user import UserStatus
from taskflow_backend.core.exceptions import ConflictException
from taskflow_backend.core.security import hash_password
from taskflow_backend.models.user import User
from taskflow_backend.repositories.user_repository import UserRepository
from taskflow_backend.schemas.requests.auth.register import UserRegistrationRequest
from taskflow_backend.schemas.responses.auth import LoginResponse
from taskflow_backend.mail.send_mail import SendMail

class UserService:
    def __init__(
        self, 
        user_repository: UserRepository,
        send_mail: SendMail
    ) -> None:
        self.user_repository = user_repository
        self.send_mail = send_mail

    async def register(self, payload: UserRegistrationRequest, background_tasks: BackgroundTasks | None) -> User:
        existing_user = await self.user_repository.get_by_email(payload.email)
        if existing_user:
            raise ConflictException(code=ErrorCode.USER_ALREADY_EXISTS)

        hashed_password = hash_password(payload.password)

        user = User(
            first_name=payload.first_name,
            last_name=payload.last_name,
            email=payload.email,
            password=hashed_password,
            status=UserStatus.ACTIVE.value,
        )

        new_user = await self.user_repository.create(user)

        background_tasks.add_task(
            self.send_mail.welcome_email,
            new_user
        )

        return new_user
    
    async def login(self, payload: LoginRequest) -> LoginResponse:
        existing_user = await self.user_repository.get_by_email(payload.email)
        if not existing_user:
            raise NotFoundException(code = ErrorCode.USER_NOT_FOUND)
        
        # verifying the user password
        if not verify_password(payload.password, existing_user.password):
            raise BadRequestException(code = ErrorCode.INVALID_CREDENTIALS)
        
        access_token = create_access_token(existing_user.id)
        refresh_token = create_refresh_token(existing_user.id)

        return LoginResponse(
            access_token = access_token,
            refresh_token = refresh_token,
            user = UserResponse.model_validate(existing_user),
        )
