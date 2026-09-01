from pydantic import BaseModel, Field
from datetime import datetime

from taskflow_backend.core.enums.priority_status import PriorityStatus
from taskflow_backend.core.enums.task_status import TaskStatus

class GetAllTasksRequest(BaseModel):
    search: str | None = Field(
        default = None,
        description = "Search term to filter tasks by title or description",
        examples = ["meeting", "client"]
    )

    start_date: datetime | None = Field(
        default = None,
        description = "Optional due date and time of the task",
        examples = ["2026-09-01T18:30:00Z"]
    )

    end_date: datetime | None = Field(
        default = None,
        description = "Optional end date and time of the task",
        examples = ["2026-09-01T18:30:00Z"]
    )

    status: TaskStatus | None = Field(
        default = None,
        description = "Optional status of the task",
        examples = [1, 3]
    )
    
    priority_status: PriorityStatus | None = Field(
        default = None,
        description = "Optional priority status of the task",
        examples = [1, 2, 3]
    )