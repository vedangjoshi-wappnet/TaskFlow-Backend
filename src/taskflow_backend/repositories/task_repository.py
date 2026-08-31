from sqlalchemy.ext.asyncio import AsyncSession
from taskflow_backend.models.task import Task
from sqlalchemy import select

class TaskRepository():
    def __init__(self, session: AsyncSession) -> None:
        self.session = session

    # Get all tasks by user Id
    async def get_all_tasks_by_user_id(self, user_id: str) -> list[Task]:
        result = await self.session.execute(
            select(Task).where(
                Task.user_id == user_id
            )
        )
        return list(result.scalars().all())

    # Create a new task for the user
    async def create_task(self, task: Task) -> Task:
        self.session.add(task)
        await self.session.commit()
        await self.session.refresh(task)
        return task