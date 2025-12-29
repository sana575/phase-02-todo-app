"""Command-line interface for the Todo Console Application.

This module provides menu-driven user interaction for managing tasks.
"""

from typing import TYPE_CHECKING

from todo_console_app.models import Task, TaskRepository

if TYPE_CHECKING:
    from todo_console_app.models import Task


# Menu text constant
MENU_TEXT = """=== Todo Application ===
1. Add Task
2. View Tasks
3. Update Task
4. Delete Task
5. Toggle Complete
6. Exit

Enter your choice (1-6): """


def show_menu() -> str:
    """Display the main menu and get user selection.

    Returns:
        The user's menu choice as a string.
    """
    print(MENU_TEXT, end="")
    return input().strip()


def get_task_id(prompt: str) -> int:
    """Prompt the user for a task ID with validation.

    Args:
        prompt: The prompt message to display.

    Returns:
        A valid positive integer task ID.
    """
    while True:
        try:
            task_id = int(input(prompt))
            if task_id > 0:
                return task_id
            print("Error: ID must be a positive number.")
        except ValueError:
            print("Error: Please enter a valid number.")


def get_task_description() -> str:
    """Prompt the user for a task description with validation.

    Returns:
        A non-empty task description.
    """
    while True:
        desc = input("Enter task description: ").strip()
        if desc:
            return desc
        print("Error: Description cannot be empty.")


def display_tasks(tasks: list[Task]) -> None:
    """Display a list of tasks in a formatted manner.

    Args:
        tasks: List of Task objects to display.
    """
    if not tasks:
        print("\nNo tasks found. Add a task to get started!")
        return

    print("\n=== Your Tasks ===")
    for task in tasks:
        status = "[X]" if task.completed else "[ ]"
        print(f"{task.id}. {status} {task.description}")


def add_task(repository: TaskRepository) -> None:
    """Add a new task to the repository.

    Args:
        repository: The TaskRepository to add the task to.
    """
    desc = get_task_description()
    task = repository.add(desc)
    print(f"Task added: ID {task.id}")


def view_tasks(repository: TaskRepository) -> None:
    """Display all tasks from the repository.

    Args:
        repository: The TaskRepository to retrieve tasks from.
    """
    tasks = repository.get_all()
    display_tasks(tasks)


def update_task(repository: TaskRepository) -> None:
    """Update an existing task's description.

    Args:
        repository: The TaskRepository containing the task.
    """
    task_id = get_task_id("Enter task ID to update: ")
    task = repository.get_by_id(task_id)
    if task:
        new_desc = get_task_description()
        repository.update(task_id, new_desc)
        print("Task updated successfully.")
    else:
        print(f"Error: Task with ID {task_id} not found.")


def delete_task(repository: TaskRepository) -> None:
    """Delete a task from the repository.

    Args:
        repository: The TaskRepository to delete the task from.
    """
    task_id = get_task_id("Enter task ID to delete: ")
    if repository.delete(task_id):
        print("Task deleted successfully.")
    else:
        print(f"Error: Task with ID {task_id} not found.")


def toggle_task(repository: TaskRepository) -> None:
    """Toggle a task's completion status.

    Args:
        repository: The TaskRepository containing the task.
    """
    task_id = get_task_id("Enter task ID to toggle: ")
    task = repository.toggle_complete(task_id)
    if task:
        status = "completed" if task.completed else "incomplete"
        print(f"Task marked as {status}.")
    else:
        print(f"Error: Task with ID {task_id} not found.")


def main_loop(repository: TaskRepository) -> None:
    """Main application loop handling user interactions.

    Args:
        repository: The TaskRepository to operate on.
    """
    while True:
        choice = show_menu()

        match choice:
            case "1":  # Add Task
                add_task(repository)

            case "2":  # View Tasks
                view_tasks(repository)

            case "3":  # Update Task
                update_task(repository)

            case "4":  # Delete Task
                delete_task(repository)

            case "5":  # Toggle Complete
                toggle_task(repository)

            case "6":  # Exit
                print("Goodbye!")
                break

            case _:
                print("Error: Invalid choice. Please enter 1-6.")
