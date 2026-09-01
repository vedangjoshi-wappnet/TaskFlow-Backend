from taskflow_backend.repositories.task_repository import TaskRepository
from taskflow_backend.repositories.user_repository import UserRepository
from taskflow_backend.core.exceptions import ConflictException, NotFoundException
from taskflow_backend.core.enums.error_code import ErrorCode
from taskflow_backend.models.task import Task
from taskflow_backend.models.user import User
from taskflow_backend.schemas.requests.task.create_task import CreateTaskRequest
from taskflow_backend.schemas.requests.task.get_all_tasks import GetAllTasksRequest

class TaskService:
    def __init__(
        self,
        task_repository: TaskRepository,
        user_repository: UserRepository
    ) -> None:
        self.task_repository = task_repository
        self.user_repository = user_repository

    async def create_task(self, current_user: User, payload: CreateTaskRequest) -> Task:
        task = Task(
            user_id = current_user.id,
            title = payload.title,
            description = payload.description,
            due_date = payload.due_date,
            priority_status = payload.priority_status
        )
        return await self.task_repository.create_task(task)

    async def get_all_tasks_of_user(self, user_id: str, request: GetAllTasksRequest) -> list[Task]:
        user = await self.user_repository.get_by_id(user_id)
        if not user:
            raise NotFoundException(code = ErrorCode.USER_NOT_FOUND)

        return await self.task_repository.get_all_tasks_by_user_id(user_id, request)

    async def get_task_by_id(self, task_id: int, user_id: str) -> Task:
        task = await self.task_repository.get_task_by_id(task_id)
        if not task:
            raise NotFoundException(code = ErrorCode.TASK_NOT_FOUND)
        
        if task.user_id != int(user_id):
            raise ConflictException(code = ErrorCode.TASK_NOT_FOUND)
        return task
