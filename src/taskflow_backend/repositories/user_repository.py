from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, update, delete
from taskflow_backend.models.user import User

class UserRepository:
    def __init__(self, session: AsyncSession) -> None:
        self.session = session

    # Get a user by email address
    async def get_by_email(self, email: str) -> User | None:
        result = await self.session.execute(
            select(User).where(
                User.email == email
            )
        )
        return result.scalar_one_or_none()

    # Get a user by id
    async def get_by_id(self, id: int) -> User | None:
        result = await self.session.execute(
            select(User).where(
                User.id == id
            )
        )
        return result.scalar_one_or_none()

    # Create a new user
    async def create(self, user: User) -> User:
        self.session.add(user)
        await self.session.commit()
        await self.session.refresh(user)
        return user