from datetime import datetime
from sqlalchemy import Boolean, Integer, DateTime, String, func
from sqlalchemy.orm import Mapped, mapped_column
from src.taskflow_backend.db.base import Base
from src.taskflow_backend.core.enums.user import UserStatus

class User(Base):
    __tablename__ = "users"

    id: Mapped[int] = mapped_column(
        autoincrement = True,
        primary_key = True
    )

    email: Mapped[str] = mapped_column(
        String(255),
        unique = True,
        nullable = False,
        index = True
    )

    password: Mapped[str] = mapped_column(
        nullable = False
    )

    first_name: Mapped[str] = mapped_column(
        String(255),
        nullable = False
    )

    last_name: Mapped[str] = mapped_column(
        String(255),
        nullable = False
    )

    status: Mapped[int] = mapped_column(
        Integer,
        nullable = False,
        default = UserStatus.ACTIVE.value,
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