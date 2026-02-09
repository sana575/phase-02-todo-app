"""Todo model for task management."""
from sqlmodel import SQLModel, Field, Relationship
from datetime import datetime
from typing import Optional
from uuid import UUID, uuid4


class Todo(SQLModel, table=True):
    """Todo model representing a task item."""

    __tablename__ = "todos"

    id: UUID = Field(default_factory=uuid4, primary_key=True)
    user_id: UUID = Field(foreign_key="users.id", index=True)
    title: str = Field(max_length=200)
    description: Optional[str] = Field(default=None, max_length=1000)
    is_complete: bool = Field(default=False)
    created_at: datetime = Field(default_factory=datetime.utcnow)
    updated_at: datetime = Field(default_factory=datetime.utcnow)

    class Config:
        json_schema_extra = {
            "example": {
                "title": "Buy groceries",
                "description": "Milk, eggs, bread",
                "is_complete": False
            }
        }


class TodoCreate(SQLModel):
    """Schema for creating a new todo."""
    title: str = Field(min_length=1, max_length=200)
    description: Optional[str] = Field(default=None, max_length=1000)


class TodoUpdate(SQLModel):
    """Schema for updating a todo."""
    title: Optional[str] = Field(default=None, min_length=1, max_length=200)
    description: Optional[str] = Field(default=None, max_length=1000)


class TodoResponse(SQLModel):
    """Schema for todo response."""
    id: UUID
    user_id: UUID
    title: str
    description: Optional[str]
    is_complete: bool
    created_at: datetime
    updated_at: datetime
