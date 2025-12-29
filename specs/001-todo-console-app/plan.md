# Implementation Plan: Todo Console Application (Phase I)

**Branch**: `001-todo-console-app` | **Date**: 2025-12-29 | **Spec**: [spec.md](spec.md)
**Input**: Feature specification from `/specs/001-todo-console-app/spec.md`

## Summary

Phase I implements a simple in-memory Python console application for task management. The application provides a menu-driven interface for adding, viewing, updating, deleting, and toggling task completion status. All data persists in memory only during the application runtime with no file or database persistence.

## Technical Context

**Language/Version**: Python 3.10+ (standard library only, no external dependencies)
**Primary Dependencies**: None (standard library only)
**Storage**: In-memory Python list/dictionary (ephemeral, lost on exit)
**Testing**: Python built-in `unittest` framework
**Target Platform**: Any system with Python 3.10+ installed (cross-platform)
**Project Type**: Single console application
**Performance Goals**: All operations complete within 1 second (NFR-001)
**Constraints**: No databases, no file storage, no web frameworks, no external services
**Scale/Scope**: Single user, in-memory data, unlimited concurrent tasks (memory-bound)

## Constitution Check

*GATE: Must pass before Phase 0 research. Re-check after Phase 1 design.*

| Principle | Requirement | Status | Notes |
|-----------|-------------|--------|-------|
| I. Spec-Driven Development | Follow Constitution → Specs → Plan → Tasks → Implement | ✅ PASS | Plan follows approved spec exactly |
| II. Agent Behavior Rules | No feature invention, no deviation from specs | ✅ PASS | Plan strictly implements approved features |
| III. Phase Governance | Phase I features only, no Phase N+1 leakage | ✅ PASS | No databases, persistence, auth, or future features |
| IV. Technology Stack | Python for backend (Phase I), no external dependencies | ✅ PASS | Standard library only, no FastAPI (future phase) |
| V. Quality Principles | Clean architecture, separation of concerns | ✅ PASS | Model-View separation via cli.py and models.py |

**Result**: ✅ ALL GATES PASS - Proceed to Phase 0 research

## Project Structure

### Documentation (this feature)

```text
specs/001-todo-console-app/
├── plan.md              # This file (/sp.plan command output)
├── data-model.md        # Entity definitions and validation
├── quickstart.md        # Setup and usage instructions
└── tasks.md             # Phase 2 output (/sp.tasks command - NOT created by /sp.plan)
```

### Source Code (repository root)

```text
todo_console_app/
├── __init__.py
├── models.py            # Task dataclass and task repository
├── cli.py               # Menu system and user interaction
└── main.py              # Application entry point

tests/
├── __init__.py
├── test_models.py       # Unit tests for Task and TaskRepository
└── test_cli.py          # Unit tests for CLI functions
```

**Structure Decision**: Single Python package with clear separation between data models (`models.py`) and user interface (`cli.py`). This follows clean architecture principles by keeping business logic independent of the presentation layer.

---

## Phase 0: Research & Design Decisions

### Key Design Decisions

#### Decision 1: In-Memory Data Structure

**Choice**: Use Python `dict` for task storage with integer keys.

**Rationale**:
- O(1) lookup, update, and delete operations
- Simple ID-based access pattern (no searching required)
- Natural fit for sequential ID generation

**Alternatives Considered**:
- `list`: Would require O(n) search for ID lookups, rejected
- `set`: Doesn't support key-value association, rejected

#### Decision 2: Task ID Generation

**Choice**: Simple counter starting at 1, incrementing for each new task.

**Rationale**:
- Predictable, user-friendly IDs
- Matches spec requirement for "unique ID"
- No ID reuse (prevents confusion if deleted IDs were reused)

**Alternatives Considered**:
- UUID: Too verbose for simple console app, rejected
- Timestamp-based: Unnecessary complexity, rejected

#### Decision 3: CLI Interaction Model

**Choice**: Numbered menu with numbered options, input via `input()` function.

**Rationale**:
- Intuitive for users familiar with console applications
- Clear separation between menu selection and data input
- Simple to implement and test

**Alternatives Considered**:
- Command-line arguments: Would require application restart for each action, rejected
- Interactive prompts without menu: Less discoverable, rejected

#### Decision 4: Error Handling Strategy

**Choice**: Try-except blocks with descriptive error messages displayed to user.

**Rationale**:
- Graceful degradation when invalid input is provided
- User-friendly messages (non-technical)
- Clear feedback for recovery

**Error Cases**:
- Invalid menu selection: Display valid options
- Non-numeric task ID: Prompt for valid input
- Task ID not found: Show "task not found" message
- Empty description: Show validation error

---

## Phase 1: Data Model

### Task Entity

```python
@dataclass
class Task:
    """Represents a single todo item."""
    id: int
    description: str
    completed: bool = False

    def __post_init__(self):
        """Validate task after initialization."""
        if not self.description:
            raise ValueError("Task description cannot be empty")
        if len(self.description) > 500:
            raise ValueError("Task description cannot exceed 500 characters")
        if self.id < 1:
            raise ValueError("Task ID must be positive")
```

### TaskRepository Class

```python
class TaskRepository:
    """In-memory storage for tasks with CRUD operations."""

    def __init__(self):
        self._tasks: dict[int, Task] = {}
        self._next_id: int = 1

    def add(self, description: str) -> Task:
        """Create and store a new task with unique ID."""
        task = Task(id=self._next_id, description=description)
        self._tasks[task.id] = task
        self._next_id += 1
        return task

    def get_all(self) -> list[Task]:
        """Return all tasks sorted by ID."""
        return sorted(self._tasks.values(), key=lambda t: t.id)

    def get_by_id(self, task_id: int) -> Task | None:
        """Retrieve task by ID, returns None if not found."""
        return self._tasks.get(task_id)

    def update(self, task_id: int, new_description: str) -> Task | None:
        """Update task description, returns updated task or None."""
        task = self._tasks.get(task_id)
        if task:
            task.description = new_description
        return task

    def delete(self, task_id: int) -> bool:
        """Delete task by ID, returns True if deleted, False if not found."""
        if task_id in self._tasks:
            del self._tasks[task_id]
            return True
        return False

    def toggle_complete(self, task_id: int) -> Task | None:
        """Toggle task completion status, returns updated task or None."""
        task = self._tasks.get(task_id)
        if task:
            task.completed = not task.completed
        return task

    def count(self) -> int:
        """Return total number of tasks."""
        return len(self._tasks)
```

---

## Phase 1: CLI Interface

### Menu Structure

```
=== Todo Application ===
1. Add Task
2. View Tasks
3. Update Task
4. Delete Task
5. Toggle Complete
6. Exit

Enter your choice (1-6):
```

### CLI Functions

```python
def show_menu() -> str:
    """Display menu and return user selection."""
    print(MENU_TEXT)
    return input("Enter your choice (1-6): ").strip()

def get_task_description() -> str:
    """Prompt user for task description with validation."""
    while True:
        desc = input("Enter task description: ").strip()
        if desc:
            return desc
        print("Error: Description cannot be empty.")

def get_task_id(prompt: str) -> int:
    """Prompt user for task ID with validation."""
    while True:
        try:
            task_id = int(input(prompt))
            if task_id > 0:
                return task_id
            print("Error: ID must be a positive number.")
        except ValueError:
            print("Error: Please enter a valid number.")

def display_tasks(tasks: list[Task]) -> None:
    """Display all tasks in a formatted table."""
    if not tasks:
        print("\nNo tasks found. Add a task to get started!")
        return

    print("\n=== Your Tasks ===")
    for task in tasks:
        status = "[X]" if task.completed else "[ ]"
        print(f"{task.id}. {status} {task.description}")

def main_loop(repository: TaskRepository) -> None:
    """Main application loop handling user interactions."""
    while True:
        choice = show_menu()

        match choice:
            case "1":  # Add Task
                desc = get_task_description()
                task = repository.add(desc)
                print(f"Task added: ID {task.id}")

            case "2":  # View Tasks
                tasks = repository.get_all()
                display_tasks(tasks)

            case "3":  # Update Task
                task_id = get_task_id("Enter task ID to update: ")
                task = repository.get_by_id(task_id)
                if task:
                    new_desc = get_task_description()
                    repository.update(task_id, new_desc)
                    print("Task updated successfully.")
                else:
                    print(f"Error: Task with ID {task_id} not found.")

            case "4":  # Delete Task
                task_id = get_task_id("Enter task ID to delete: ")
                if repository.delete(task_id):
                    print("Task deleted successfully.")
                else:
                    print(f"Error: Task with ID {task_id} not found.")

            case "5":  # Toggle Complete
                task_id = get_task_id("Enter task ID to toggle: ")
                task = repository.toggle_complete(task_id)
                if task:
                    status = "completed" if task.completed else "incomplete"
                    print(f"Task marked as {status}.")
                else:
                    print(f"Error: Task with ID {task_id} not found.")

            case "6":  # Exit
                print("Goodbye!")
                break

            case _:
                print("Error: Invalid choice. Please enter 1-6.")
```

---

## Phase 1: Quickstart Guide

### Installation

```bash
# No installation required - pure Python standard library
cd todo_console_app
python main.py
```

### Usage

1. Run the application: `python main.py`
2. Select an option from the menu (1-5)
3. Follow prompts for task operations
4. Select "6" to exit

### Example Session

```
=== Todo Application ===
1. Add Task
2. View Tasks
3. Update Task
4. Delete Task
5. Toggle Complete
6. Exit

Enter your choice (1-6): 1
Enter task description: Buy groceries

Task added: ID 1

=== Todo Application ===
1. Add Task
2. View Tasks
3. Update Task
4. Delete Task
5. Toggle Complete
6. Exit

Enter your choice (1-6): 2

=== Your Tasks ===
1. [ ] Buy groceries

=== Todo Application ===
...
```

---

## Complexity Tracking

> **No Constitution violations detected.** The design follows all constitutional principles with minimal complexity appropriate for a Phase I console application.

---

## Next Steps

**Phase 2**: Run `/sp.tasks` to generate atomic implementation tasks based on this plan.
