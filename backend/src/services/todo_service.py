"""Todo service for CRUD operations with user ownership validation."""
from sqlmodel import Session, select
from typing import List, Optional
from uuid import UUID
from datetime import datetime

from src.models.todo import Todo, TodoCreate, TodoUpdate


def create_todo(session: Session, user_id: UUID, todo_data: TodoCreate) -> Todo:
    """Create a new todo for the authenticated user."""
    todo = Todo(
        user_id=user_id,
        title=todo_data.title.strip(),
        description=todo_data.description.strip() if todo_data.description else None
    )

    session.add(todo)
    session.commit()
    session.refresh(todo)

    return todo


def get_todos(session: Session, user_id: UUID) -> List[Todo]:
    """Get all todos for the authenticated user, ordered by creation date (newest first)."""
    statement = (
        select(Todo)
        .where(Todo.user_id == user_id)
        .order_by(Todo.created_at.desc())
    )
    todos = session.exec(statement).all()
    return list(todos)


def get_todo(session: Session, todo_id: UUID, user_id: UUID) -> Optional[Todo]:
    """Get a specific todo by ID with ownership check."""
    todo = session.get(Todo, todo_id)

    if not todo:
        return None

    # Verify ownership
    if todo.user_id != user_id:
        return None

    return todo


def update_todo(
    session: Session,
    todo_id: UUID,
    user_id: UUID,
    todo_data: TodoUpdate
) -> Optional[Todo]:
    """Update a todo with ownership check."""
    todo = get_todo(session, todo_id, user_id)

    if not todo:
        return None

    # Update fields if provided
    if todo_data.title is not None:
        todo.title = todo_data.title.strip()
    if todo_data.description is not None:
        todo.description = todo_data.description.strip() if todo_data.description else None

    todo.updated_at = datetime.utcnow()

    session.add(todo)
    session.commit()
    session.refresh(todo)

    return todo


def delete_todo(session: Session, todo_id: UUID, user_id: UUID) -> bool:
    """Delete a todo with ownership check."""
    todo = get_todo(session, todo_id, user_id)

    if not todo:
        return False

    session.delete(todo)
    session.commit()

    return True


def toggle_complete(session: Session, todo_id: UUID, user_id: UUID, is_complete: bool) -> Optional[Todo]:
    """Toggle todo completion status with ownership check."""
    todo = get_todo(session, todo_id, user_id)

    if not todo:
        return None

    todo.is_complete = is_complete
    todo.updated_at = datetime.utcnow()

    session.add(todo)
    session.commit()
    session.refresh(todo)

    return todo
