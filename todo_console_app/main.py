"""Main entry point for the Todo Console Application."""

from todo_console_app.cli import main_loop
from todo_console_app.models import TaskRepository


def main() -> None:
    """Application entry point.

    Initializes the task repository and starts the main menu loop.
    All data persists in memory only during runtime.
    """
    repository = TaskRepository()
    main_loop(repository)


if __name__ == "__main__":
    main()
