# Quickstart: Todo Console Application (Phase I)

## Prerequisites

- Python 3.10 or higher
- No external dependencies required

## Installation

```bash
# Clone the repository
git clone <repository-url>
cd todo-app

# No pip install needed - pure Python standard library
```

## Running the Application

```bash
cd todo_console_app
python main.py
```

## Usage Guide

### Main Menu Options

| Option | Action |
|--------|--------|
| 1 | Add a new task |
| 2 | View all tasks |
| 3 | Update a task |
| 4 | Delete a task |
| 5 | Toggle task completion |
| 6 | Exit the application |

### Adding a Task

1. Select option `1` from the menu
2. Enter task description when prompted
3. Task is saved with a unique ID

### Viewing Tasks

1. Select option `2` from the menu
2. All tasks are displayed with ID, status, and description
3. Completed tasks show `[X]`, incomplete show `[ ]`

### Updating a Task

1. Select option `3` from the menu
2. Enter the ID of the task to update
3. Enter the new description

### Deleting a Task

1. Select option `4` from the menu
2. Enter the ID of the task to delete
3. Task is permanently removed

### Toggling Completion

1. Select option `5` from the menu
2. Enter the ID of the task to toggle
3. Task status changes between complete/incomplete

## Example Session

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
1. Add Task
2. View Tasks
3. Update Task
4. Delete Task
5. Toggle Complete
6. Exit

Enter your choice (1-6): 5
Enter task ID to toggle: 1
Task marked as completed.

=== Todo Application ===
1. Add Task
2. View Tasks
3. Update Task
4. Delete Task
5. Toggle Complete
6. Exit

Enter your choice (1-6): 6
Goodbye!
```

## Testing

```bash
# Run all tests
cd todo_console_app
python -m pytest tests/ -v

# Or using unittest
python -m unittest discover -s tests -v
```

## Limitations (Phase I)

- Data persists only during application runtime
- No ability to save/load tasks
- Single user only
- No task sorting or filtering
- No categories or tags
