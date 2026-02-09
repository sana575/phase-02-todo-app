"""User model for authentication."""
from sqlmodel import SQLModel, Field
from datetime import datetime
from typing import Optional
from uuid import UUID, uuid4


class User(SQLModel, table=True):
    """User model representing an authenticated user account."""

    __tablename__ = "users"

    id: UUID = Field(default_factory=uuid4, primary_key=True)
    email: str = Field(unique=True, index=True, max_length=255)
    password_hash: str = Field(max_length=255)
    created_at: datetime = Field(default_factory=datetime.utcnow)
    updated_at: datetime = Field(default_factory=datetime.utcnow)

    class Config:
        json_schema_extra = {
            "example": {
                "email": "user@example.com",
                "created_at": "2026-02-07T10:30:00Z",
                "updated_at": "2026-02-07T10:30:00Z"
            }
        }


class UserCreate(SQLModel):
    """Schema for creating a new user."""
    email: str = Field(max_length=255)
    password: str = Field(min_length=8)


class UserResponse(SQLModel):
    """Schema for user response (without password)."""
    id: UUID
    email: str
    created_at: datetime
    updated_at: datetime
