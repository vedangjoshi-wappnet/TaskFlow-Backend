from fastapi import APIRouter, Depends, Query

from taskflow_backend.api.dependencies import (
    get_current_user,
    get_language,
    get_task_service,
)
from taskflow_backend.core.enums.language import Language
from taskflow_backend.core.enums.success_code import SuccessCode
from taskflow_backend.models.user import User
from taskflow_backend.schemas.common import SuccessResponse
from taskflow_backend.schemas.requests.task.get_all_tasks import GetAllTasksRequest
from taskflow_backend.schemas.responses.task import TaskResponse
from taskflow_backend.services.task_service import TaskService
from taskflow_backend.utils.response import success_response
from taskflow_backend.schemas.requests.task.create_task import CreateTaskRequest

router = APIRouter(
    prefix="/tasks",
    tags=["Tasks"],
    dependencies=[Depends(get_current_user)],
)

@router.post("", response_model=SuccessResponse[TaskResponse])
async def add_task(
    payload: CreateTaskRequest,
    current_user: User = Depends(get_current_user),
    task_service: TaskService = Depends(get_task_service),
    language: Language = Depends(get_language),
) -> SuccessResponse[TaskResponse]:
    task = await task_service.create_task(current_user, payload)
    return success_response(
        code = SuccessCode.NEW_TASK_CREATED_SUCCESSFULLY,
        data = TaskResponse.model_validate(task),
        language = language
    )

@router.get("/{task_id}", response_model=SuccessResponse[TaskResponse])
async def get_my_task(
    task_id: int,
    current_user: User = Depends(get_current_user),
    task_service: TaskService = Depends(get_task_service),
    language: Language = Depends(get_language),
) -> SuccessResponse[TaskResponse]:
    task = await task_service.get_task_by_id(task_id, current_user.id)

    return success_response(
        code=SuccessCode.TASK_RETRIEVED_SUCCESSFULLY,
        data=TaskResponse.model_validate(task),
        language=language,
    )

@router.get("", response_model=SuccessResponse[list[TaskResponse]])
async def get_my_tasks(
    request: GetAllTasksRequest = Query(),
    current_user: User = Depends(get_current_user),
    task_service: TaskService = Depends(get_task_service),
    language: Language = Depends(get_language),
) -> SuccessResponse[list[TaskResponse]]:
    tasks = await task_service.get_all_tasks_of_user(current_user.id, request)

    return success_response(
        code=SuccessCode.ALL_TASKS_RETRIEVED_SUCCESSFULLY,
        data=[TaskResponse.model_validate(task) for task in tasks],
        language=language,
    )
