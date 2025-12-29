# Data Model: Todo Console Application (Phase I)

## Task Entity

| Field | Type | Constraints | Description |
|-------|------|-------------|-------------|
| `id` | `int` | >= 1, unique, auto-incremented | Unique identifier for each task |
| `description` | `str` | 1-500 characters, required | Task text content |
| `completed` | `bool` | default `False` | Completion status flag |

## Validation Rules

### Task Creation
- `description` MUST NOT be empty
- `description` MUST NOT exceed 500 characters
- `id` MUST be assigned by the system (user cannot specify)

### Task Update
- New `description` MUST NOT be empty
- New `description` MUST NOT exceed 500 characters
- `completed` status is preserved during description update

### Task Toggle
- Only `completed` field is modified
- Value is toggled: `True` -> `False`, `False` -> `True`

## TaskRepository Class

### Storage Structure

```python
_tasks: dict[int, Task]    # Key = task ID, Value = Task instance
_next_id: int              # Counter for next task ID (starts at 1)
```

### Operations

| Method | Parameters | Returns | Behavior |
|--------|------------|---------|----------|
| `add()` | `description: str` | `Task` | Creates task with next available ID |
| `get_all()` | None | `list[Task]` | Returns all tasks sorted by ID |
| `get_by_id()` | `task_id: int` | `Task \| None` | Returns task or None if not found |
| `update()` | `task_id: int, new_description: str` | `Task \| None` | Updates description, returns updated task |
| `delete()` | `task_id: int` | `bool` | True if deleted, False if not found |
| `toggle_complete()` | `task_id: int` | `Task \| None` | Toggles completion, returns updated task |
| `count()` | None | `int` | Returns total number of tasks |

## Error Handling

### Validation Errors
- `ValueError` raised when description is empty or too long
- User-friendly error messages displayed in CLI

### Not Found Errors
- Methods return `None` when task ID not found
- `delete()` returns `False` when task not found
- CLI layer displays appropriate error messages

## Persistence Model

**Ephemeral (in-memory only)**:
- Data stored in Python dictionary during runtime
- All data lost when application exits
- No file or database persistence in Phase I
