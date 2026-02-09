"""Todo API endpoints."""
from fastapi import APIRouter, Depends, HTTPException, status
from sqlmodel import Session
from typing import List
from uuid import UUID

from src.config import get_session
from src.models.todo import TodoCreate, TodoUpdate, TodoResponse
from src.services import todo_service
from src.middleware.auth import get_current_user

router = APIRouter(prefix="/todos", tags=["Todos"])


@router.post("", response_model=TodoResponse, status_code=status.HTTP_201_CREATED)
async def create_todo(
    todo_data: TodoCreate,
    current_user: dict = Depends(get_current_user),
    session: Session = Depends(get_session)
):
    """Create a new todo for the authenticated user."""
    user_id = UUID(current_user["id"])
    todo = todo_service.create_todo(session, user_id, todo_data)

    return TodoResponse(
        id=todo.id,
        user_id=todo.user_id,
        title=todo.title,
        description=todo.description,
        is_complete=todo.is_complete,
        created_at=todo.created_at,
        updated_at=todo.updated_at
    )


@router.get("", response_model=List[TodoResponse])
async def list_todos(
    current_user: dict = Depends(get_current_user),
    session: Session = Depends(get_session)
):
    """List all todos for the authenticated user."""
    user_id = UUID(current_user["id"])
    todos = todo_service.get_todos(session, user_id)

    return [
        TodoResponse(
            id=todo.id,
            user_id=todo.user_id,
            title=todo.title,
            description=todo.description,
            is_complete=todo.is_complete,
            created_at=todo.created_at,
            updated_at=todo.updated_at
        )
        for todo in todos
    ]


@router.get("/{todo_id}", response_model=TodoResponse)
async def get_todo(
    todo_id: UUID,
    current_user: dict = Depends(get_current_user),
    session: Session = Depends(get_session)
):
    """Get a specific todo by ID."""
    user_id = UUID(current_user["id"])
    todo = todo_service.get_todo(session, todo_id, user_id)

    if not todo:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Todo not found"
        )

    return TodoResponse(
        id=todo.id,
        user_id=todo.user_id,
        title=todo.title,
        description=todo.description,
        is_complete=todo.is_complete,
        created_at=todo.created_at,
        updated_at=todo.updated_at
    )


@router.put("/{todo_id}", response_model=TodoResponse)
async def update_todo(
    todo_id: UUID,
    todo_data: TodoUpdate,
    current_user: dict = Depends(get_current_user),
    session: Session = Depends(get_session)
):
    """Update a todo."""
    user_id = UUID(current_user["id"])
    todo = todo_service.update_todo(session, todo_id, user_id, todo_data)

    if not todo:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Todo not found"
        )

    return TodoResponse(
        id=todo.id,
        user_id=todo.user_id,
        title=todo.title,
        description=todo.description,
        is_complete=todo.is_complete,
        created_at=todo.created_at,
        updated_at=todo.updated_at
    )


@router.delete("/{todo_id}", response_model=dict)
async def delete_todo(
    todo_id: UUID,
    current_user: dict = Depends(get_current_user),
    session: Session = Depends(get_session)
):
    """Delete a todo."""
    user_id = UUID(current_user["id"])
    success = todo_service.delete_todo(session, todo_id, user_id)

    if not success:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Todo not found"
        )

    return {"message": "Todo deleted successfully"}


@router.patch("/{todo_id}/complete", response_model=TodoResponse)
async def complete_todo(
    todo_id: UUID,
    current_user: dict = Depends(get_current_user),
    session: Session = Depends(get_session)
):
    """Mark a todo as complete."""
    user_id = UUID(current_user["id"])
    todo = todo_service.toggle_complete(session, todo_id, user_id, True)

    if not todo:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Todo not found"
        )

    return TodoResponse(
        id=todo.id,
        user_id=todo.user_id,
        title=todo.title,
        description=todo.description,
        is_complete=todo.is_complete,
        created_at=todo.created_at,
        updated_at=todo.updated_at
    )


@router.patch("/{todo_id}/incomplete", response_model=TodoResponse)
async def incomplete_todo(
    todo_id: UUID,
    current_user: dict = Depends(get_current_user),
    session: Session = Depends(get_session)
):
    """Mark a todo as incomplete."""
    user_id = UUID(current_user["id"])
    todo = todo_service.toggle_complete(session, todo_id, user_id, False)

    if not todo:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Todo not found"
        )

    return TodoResponse(
        id=todo.id,
        user_id=todo.user_id,
        title=todo.title,
        description=todo.description,
        is_complete=todo.is_complete,
        created_at=todo.created_at,
        updated_at=todo.updated_at
    )
