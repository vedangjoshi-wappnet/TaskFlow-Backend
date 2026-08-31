from taskflow_backend.db.base import Base
from sqlalchemy import DateTime, String, ForeignKey, func
from sqlalchemy.orm import Mapped, mapped_column, relationship
from taskflow_backend.core.enums.task_status import TaskStatus
from taskflow_backend.core.enums.priority_status import PriorityStatus
from datetime import datetime

class Task(Base):
    __tablename__ = "tasks"

    id: Mapped[int] = mapped_column(
        autoincrement = True,
        primary_key = True
    )

    user_id: Mapped[int] = mapped_column(
        ForeignKey("users.id"),
        nullable = False,
        index = True
    )

    user: Mapped["User"] = relationship(
        back_populates = "tasks"
    )

    title: Mapped[str] = mapped_column(
        String(200),
        nullable = False
    )

    description: Mapped[str] = mapped_column(
        nullable = False
    )

    status: Mapped[int] = mapped_column(
        default = TaskStatus.PENDING.value
    )

    priority_status: Mapped[int] = mapped_column(
        default = PriorityStatus.LOW.value
    )

    due_date: Mapped[datetime | None] = mapped_column(
        DateTime(timezone=True),
        nullable=True
    )

    completed_at: Mapped[datetime | None] = mapped_column(
        DateTime(timezone=True),
        nullable=True
    )

    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone = True),
        server_default = func.now(),
        nullable = False
    )

    updated_at: Mapped[datetime] = mapped_column(
        DateTime(timezone = True),
        server_default = func.now(),
        onupdate = func.now(),
        nullable = False
    )