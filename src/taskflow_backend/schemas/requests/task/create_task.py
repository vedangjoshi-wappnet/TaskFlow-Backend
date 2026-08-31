from pydantic import BaseModel, Field, field_validator
from datetime import datetime, timezone
from taskflow_backend.core.enums.priority_status import PriorityStatus

class CreateTaskRequest(BaseModel):
    title: str = Field(
        ...,
        min_length = 10,
        description = "Title of the task",
        examples = ["Send mail to the client"]
    )

    description: str = Field(
        ...,
        description = "Description of the task",
        examples = ["Send a mail to the client for the discussion meeting regarding xyz feature implementation."]
    )

    due_date: datetime | None = Field(
        default = None,
        description = "Optional due date and time of the task",
        examples = ["2026-09-01T18:30:00Z"]
    )

    priority_status: PriorityStatus | None = Field(
        default = None,
        description = "Optional priority status of the task",
        examples = [1]
    )

    @field_validator("due_date")
    @classmethod
    def validate_due_date(cls, value: datetime | None):
        if value is None:
            return value

        # Ensure the datetime is timezone-aware
        if value.tzinfo is None:
            raise ValueError("Due date must include a timezone.")

        current_utc = datetime.now(timezone.utc)

        # Convert supplied date to UTC before comparison
        due_date_utc = value.astimezone(timezone.utc)

        if due_date_utc < current_utc:
            raise ValueError("Due date must be today or a future date.")

        return value
