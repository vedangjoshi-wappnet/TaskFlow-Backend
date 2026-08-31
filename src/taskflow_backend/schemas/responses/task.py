from pydantic import BaseModel, ConfigDict
from taskflow_backend.core.enums.task_status import TaskStatus
from taskflow_backend.core.enums.priority_status import PriorityStatus
from datetime import datetime

class TaskResponse(BaseModel):
    model_config = ConfigDict(
        from_attributes=True,
    )

    id: int
    user_id: int
    title: str
    description: str
    status: TaskStatus
    priority_status: PriorityStatus
    due_date: datetime | None = None
    completed_at: datetime | None = None
    created_at: datetime | None = None
    updated_at: datetime | None = None