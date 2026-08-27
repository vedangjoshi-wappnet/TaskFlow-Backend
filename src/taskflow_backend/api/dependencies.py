from fastapi import Depends
from sqlalchemy.ext.asyncio import AsyncSession

from taskflow_backend.db.database import get_db
from taskflow_backend.repositories.user_repository import UserRepository
from taskflow_backend.services.user_service import UserService

def get_user_service(db: AsyncSession = Depends(get_db)) -> UserService:
    user_repository = UserRepository(db)
    
    return UserService(user_repository)