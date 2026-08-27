from datetime import datetime
from pydantic import BaseModel, ConfigDict, EmailStr
from taskflow_backend.core.enums.user import UserStatus

class UserResponse(BaseModel):
    model_config = ConfigDict(
        from_attributes=True,
    )

    id: int
    email: EmailStr
    first_name: str
    last_name: str
    status: UserStatus
    created_at: datetime | None = None
    updated_at: datetime | None = None

class LoginResponse(BaseModel):
    model_config = ConfigDict(
        from_attributes = True
    )

    access_token: str
    refresh_token: str
    user: UserResponse
    
