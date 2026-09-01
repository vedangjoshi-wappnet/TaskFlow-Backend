from fastapi import Depends, Header
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer
from jose import JWTError, jwt
from sqlalchemy.ext.asyncio import AsyncSession

from taskflow_backend.core.config import settings
from taskflow_backend.core.enums.error_code import ErrorCode
from taskflow_backend.core.enums.language import Language
from taskflow_backend.core.exceptions import UnauthorizedException
from taskflow_backend.db.database import get_db
from taskflow_backend.mail.send_mail import SendMail
from taskflow_backend.models.user import User
from taskflow_backend.repositories.task_repository import TaskRepository
from taskflow_backend.repositories.user_repository import UserRepository
from taskflow_backend.services.task_service import TaskService
from taskflow_backend.services.user_service import UserService
from taskflow_backend.mail.service import MailService

bearer_scheme = HTTPBearer(auto_error=False)


def get_language(accept_language: str | None = Header(default=None)) -> Language:
    """Resolve the requested language, defaulting to English."""
    if not accept_language:
        return Language.EN

    language_code = accept_language.split(",")[0].split("-")[0].strip().lower()
    return next(
        (language for language in Language if language.value == language_code),
        Language.EN,
    )


async def get_current_user(
    credentials: HTTPAuthorizationCredentials | None = Depends(bearer_scheme),
    db: AsyncSession = Depends(get_db),
) -> User:
    if credentials is None:
        raise UnauthorizedException(code=ErrorCode.UNAUTHORIZED)

    try:
        payload = jwt.decode(
            credentials.credentials,
            settings.jwt_secret_key,
            algorithms=[settings.jwt_algorithm],
        )

        if payload.get("type") != "access":
            raise UnauthorizedException(code=ErrorCode.UNAUTHORIZED)

        user_id = payload.get("sub")
        if not user_id:
            raise UnauthorizedException(code=ErrorCode.UNAUTHORIZED)

    except JWTError:
        raise UnauthorizedException(code=ErrorCode.UNAUTHORIZED)

    user = await UserRepository(db).get_by_id(int(user_id))
    if not user:
        raise UnauthorizedException(code=ErrorCode.UNAUTHORIZED)

    return user

def get_user_service(db: AsyncSession = Depends(get_db)) -> UserService:
    user_repository = UserRepository(db)
    send_mail = get_send_mail(mail_service=get_mail_service())

    return UserService(
        user_repository=user_repository,
        send_mail=send_mail,
    )

def get_task_service(db: AsyncSession = Depends(get_db)) -> TaskService:
    return TaskService(
        task_repository=TaskRepository(db),
        user_repository=UserRepository(db),
    )

def get_mail_service() -> MailService:
    return MailService()

def get_send_mail(mail_service: MailService = Depends(get_mail_service)) -> SendMail:
    return SendMail(mail_service=mail_service)