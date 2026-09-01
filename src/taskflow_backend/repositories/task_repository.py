from sqlalchemy.ext.asyncio import AsyncSession
from taskflow_backend.models.task import Task
from sqlalchemy import select, or_
from taskflow_backend.schemas.requests.task.get_all_tasks import GetAllTasksRequest

class TaskRepository():
    def __init__(self, session: AsyncSession) -> None:
        self.session = session

    # Get all tasks by user Id
    async def get_all_tasks_by_user_id(self, user_id: str, request: GetAllTasksRequest) -> list[Task]:
        query = select(Task).where(
            Task.user_id == user_id
        )

        if request.search:
            search = f"%{request.search}%"

            query = query.where(
                or_(
                    Task.title.ilike(search),
                    Task.description.ilike(search)
                )
            )

        if request.status is not None:
            query = query.where(Task.status == request.status)

        if request.priority_status is not None:
            query = query.where(Task.priority_status == request.priority_status)

        if request.start_date is not None:
            query = query.where(Task.due_date >= request.start_date)

        if request.end_date is not None:
            query = query.where(Task.due_date <= request.end_date)

        result = await self.session.execute(query)
        return list(result.scalars().all())

        
    # Create a new task for the user
    async def create_task(self, task: Task) -> Task:
        self.session.add(task)
        await self.session.commit()
        await self.session.refresh(task)
        return task

    # Get a task by its ID
    async def get_task_by_id(self, task_id: int) -> Task:
        result = await self.session.execute(
            select(Task).where(
                Task.id == task_id
            )
        )
        return result.scalars().first()