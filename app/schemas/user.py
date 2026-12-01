"""Pydantic request / response schemas for authentication."""

from datetime import datetime
from typing import Annotated

from pydantic import BaseModel, ConfigDict, EmailStr, Field, StringConstraints

# Non-empty string, surrounding whitespace stripped
Name = Annotated[str, StringConstraints(strip_whitespace=True, min_length=1, max_length=100)]


class UserCreate(BaseModel):
    """Payload sent by the registration form."""

    first_name: Name
    last_name: Name
    email: EmailStr
    password: str = Field(min_length=8, max_length=128)


class UserLogin(BaseModel):
    """Payload sent by the login form."""

    email: EmailStr
    password: str


class UserRead(BaseModel):
    """User returned to the front-end (never the password)."""

    model_config = ConfigDict(from_attributes=True)

    id: int
    first_name: str
    last_name: str
    email: EmailStr
    created_at: datetime


class Token(BaseModel):
    """Login response: JWT + logged-in user."""

    access_token: str
    token_type: str = "bearer"
    user: UserRead
