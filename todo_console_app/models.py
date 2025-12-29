"""Data models for the Todo Console Application.

This module contains the Task dataclass and TaskRepository class
for managing todo items in memory.
"""

from dataclasses import dataclass
from typing import Any


@dataclass
class Task:
    """Represents a single todo item.

    Attributes:
        id: Unique identifier for the task (positive integer).
        description: Text content of the task (1-500 characters).
        completed: Whether the task has been completed (default False).
    """

    id: int
    description: str
    completed: bool = False

    def __post_init__(self) -> None:
        """Validate task after initialization."""
        if not self.description:
            raise ValueError("Task description cannot be empty")
        if len(self.description) > 500:
            raise ValueError("Task description cannot exceed 500 characters")
        if self.id < 1:
            raise ValueError("Task ID must be positive")

    def to_dict(self) -> dict[str, Any]:
        """Convert task to dictionary for testing purposes."""
        return {
            "id": self.id,
            "description": self.description,
            "completed": self.completed,
        }


class TaskRepository:
    """In-memory storage for tasks with CRUD operations.

    Uses a dictionary for O(1) lookup, update, and delete operations.
    Task IDs are assigned sequentially starting from 1.
    """

    def __init__(self) -> None:
        """Initialize an empty task repository."""
        self._tasks: dict[int, Task] = {}
        self._next_id: int = 1

    def add(self, description: str) -> Task:
        """Create and store a new task with a unique ID.

        Args:
            description: The text content of the task.

        Returns:
            The newly created Task instance.
        """
        task = Task(id=self._next_id, description=description)
        self._tasks[task.id] = task
        self._next_id += 1
        return task

    def get_all(self) -> list[Task]:
        """Return all tasks sorted by ID.

        Returns:
            A list of all tasks in ID order.
        """
        return sorted(self._tasks.values(), key=lambda t: t.id)

    def get_by_id(self, task_id: int) -> Task | None:
        """Retrieve a task by its ID.

        Args:
            task_id: The ID of the task to retrieve.

        Returns:
            The Task if found, None otherwise.
        """
        return self._tasks.get(task_id)

    def update(self, task_id: int, new_description: str) -> Task | None:
        """Update a task's description.

        Args:
            task_id: The ID of the task to update.
            new_description: The new description text.

        Returns:
            The updated Task if found, None otherwise.
        """
        task = self._tasks.get(task_id)
        if task:
            task.description = new_description
        return task

    def delete(self, task_id: int) -> bool:
        """Delete a task by its ID.

        Args:
            task_id: The ID of the task to delete.

        Returns:
            True if the task was deleted, False if not found.
        """
        if task_id in self._tasks:
            del self._tasks[task_id]
            return True
        return False

    def toggle_complete(self, task_id: int) -> Task | None:
        """Toggle a task's completion status.

        Args:
            task_id: The ID of the task to toggle.

        Returns:
            The updated Task if found, None otherwise.
        """
        task = self._tasks.get(task_id)
        if task:
            task.completed = not task.completed
        return task

    def count(self) -> int:
        """Return the total number of tasks.

        Returns:
            The count of tasks in the repository.
        """
        return len(self._tasks)

    def clear(self) -> None:
        """Clear all tasks (useful for testing)."""
        self._tasks.clear()
        self._next_id = 1
