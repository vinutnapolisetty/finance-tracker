
from datetime import datetime
from uuid import UUID

from pydantic import BaseModel, EmailStr, ConfigDict


# Request received from frontend during Google Sign-In
class GoogleLoginRequest(BaseModel):
    id_token: str


# User information returned by the backend
class UserResponse(BaseModel):
    id: UUID
    email: EmailStr
    full_name: str | None = None
    profile_picture: str | None = None
    is_active: bool
    created_at: datetime

    model_config = ConfigDict(from_attributes=True)


# Response returned after successful Google Sign-In
class GoogleLoginResponse(BaseModel):
    access_token: str
    token_type: str = "bearer"
    expires_in: int
    user: UserResponse


# Response for the currently authenticated user
class CurrentUserResponse(UserResponse):
    pass
