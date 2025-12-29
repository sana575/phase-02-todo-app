# Tasks: Todo Console Application (Phase I)

**Input**: Design documents from `/specs/001-todo-console-app/`
**Prerequisites**: plan.md (required), spec.md (required), data-model.md (required)

**Organization**: Tasks are grouped by component to enable independent implementation and testing.

## Format: `[ID] [P?] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- Include exact file paths in descriptions

---

## Phase 1: Project Setup

**Purpose**: Initialize project structure and configuration

- [X] T001 Create `todo_console_app/__init__.py` with package documentation
- [X] T002 Create `tests/__init__.py` with test package documentation
- [X] T003 [P] Add basic test discovery to `tests/__init__.py`

---

## Phase 2: Data Model (Foundation - BLOCKS all user stories)

**Purpose**: Core data structures that all features depend on

**CRITICAL**: No user story work can begin until this phase is complete

- [X] T004 Create `todo_console_app/models.py` with Task dataclass
  - Fields: `id: int`, `description: str`, `completed: bool = False`
  - Add `__post_init__` validation for non-empty description
  - Add `__post_init__` validation for max 500 characters
  - Add `__post_init__` validation for positive ID

- [X] T005 Create `todo_console_app/models.py` with TaskRepository class
  - Initialize `_tasks: dict[int, Task]` for storage
  - Initialize `_next_id: int = 1` for ID generation
  - Implement `add(description: str) -> Task`
  - Implement `get_all() -> list[Task]` (sorted by ID)
  - Implement `get_by_id(task_id: int) -> Task | None`
  - Implement `update(task_id: int, new_description: str) -> Task | None`
  - Implement `delete(task_id: int) -> bool`
  - Implement `toggle_complete(task_id: int) -> Task | None`
  - Implement `count() -> int`

**Checkpoint**: Foundation ready - user story implementation can now begin in parallel

---

## Phase 3: CLI Infrastructure

**Purpose**: Menu system and input handling used by all features

- [X] T006 Create `todo_console_app/cli.py` with `MENU_TEXT` constant
  - Define menu with 6 options: Add, View, Update, Delete, Toggle, Exit

- [X] T007 Create `todo_console_app/cli.py` with `show_menu() -> str` function
  - Print menu text
  - Get and return user input

- [X] T008 Create `todo_console_app/cli.py` with `get_task_id(prompt: str) -> int` function
  - Loop until valid positive integer is entered
  - Handle ValueError for non-numeric input
  - Print appropriate error messages

- [X] T009 Create `todo_console_app/cli.py` with `get_task_description() -> str` function
  - Loop until non-empty description is entered
  - Print error for empty input

- [X] T010 Create `todo_console_app/cli.py` with `display_tasks(tasks: list[Task]) -> None` function
  - Print "No tasks found" message if list is empty
  - Print each task with ID, status indicator ([X] or [X]), and description
  - Sort tasks by ID (already sorted by repository)

**Checkpoint**: CLI infrastructure ready - feature implementation can now begin

---

## Phase 4: Add Task Feature (User Story 1)

**Purpose**: Allow users to add new tasks to the list

- [X] T011 [P] Add `add_task(repository: TaskRepository) -> None` to `cli.py`
  - Call `get_task_description()` to get user input
  - Call `repository.add(description)` to create task
  - Print confirmation with task ID

- [X] T012 [P] Add unit tests in `tests/test_cli.py` for add task flow
  - Test task creation with valid input
  - Test task gets unique ID
  - Test empty description rejection

---

## Phase 5: View Task List Feature (User Story 2)

**Purpose**: Display all tasks with their completion status

- [X] T013 [P] Add `view_tasks(repository: TaskRepository) -> None` to `cli.py`
  - Call `repository.get_all()` to retrieve tasks
  - Call `display_tasks(tasks)` to show results

- [X] T014 [P] Add unit tests in `tests/test_cli.py` for view tasks flow
  - Test empty list display
  - Test single task display
  - Test multiple tasks display with correct status

---

## Phase 6: Update Task Feature (User Story 3)

**Purpose**: Modify task descriptions

- [X] T015 [P] Add `update_task(repository: TaskRepository) -> None` to `cli.py`
  - Call `get_task_id()` with "Enter task ID to update: " prompt
  - Call `repository.get_by_id()` to check if task exists
  - If task exists: call `get_task_description()` then `repository.update()`
  - Print success or error message

- [X] T016 [P] Add unit tests in `tests/test_cli.py` for update task flow
  - Test successful update with valid ID and description
  - Test error message for invalid task ID
  - Test error message for empty description

---

## Phase 7: Delete Task Feature (User Story 4)

**Purpose**: Remove tasks from the list

- [X] T017 [P] Add `delete_task(repository: TaskRepository) -> None` to `cli.py`
  - Call `get_task_id()` with "Enter task ID to delete: " prompt
  - Call `repository.delete()` to remove task
  - Print success or error message

- [X] T018 [P] Add unit tests in `tests/test_cli.py` for delete task flow
  - Test successful deletion with valid ID
  - Test error message for invalid task ID
  - Test remaining tasks are unaffected

---

## Phase 8: Toggle Complete Feature (User Story 5)

**Purpose**: Switch task completion status

- [X] T019 [P] Add `toggle_task(repository: TaskRepository) -> None` to `cli.py`
  - Call `get_task_id()` with "Enter task ID to toggle: " prompt
  - Call `repository.toggle_complete()` to flip status
  - Print completion status (completed/incomplete)
  - Print error message if task not found

- [X] T020 [P] Add unit tests in `tests/test_cli.py` for toggle task flow
  - Test incomplete to complete toggle
  - Test complete to incomplete toggle
  - Test error message for invalid task ID

---

## Phase 9: Application Entry Point

**Purpose**: Tie everything together with main loop and startup/exit

- [X] T021 Create `todo_console_app/main.py` with main entry point
  - Import TaskRepository from models
  - Import CLI functions from cli
  - Create main() function
  - Initialize TaskRepository instance
  - Call main_loop() function

- [X] T022 Create `todo_console_app/cli.py` with `main_loop(repository: TaskRepository) -> None`
  - While True loop
  - Call `show_menu()` to get user choice
  - Match statement for options 1-6:
    - "1": call `add_task()`
    - "2": call `view_tasks()`
    - "3": call `update_task()`
    - "4": call `delete_task()`
    - "5": call `toggle_task()`
    - "6": print "Goodbye!" and break
    - "_": print "Invalid choice" error

**Checkpoint**: Application complete - all features integrated

---

## Phase 10: Model Tests

**Purpose**: Comprehensive unit tests for data layer

- [X] T023 Create `tests/test_models.py` with Task dataclass tests
  - Test valid task creation
  - Test empty description raises ValueError
  - Test description > 500 chars raises ValueError
  - Test negative ID raises ValueError
  - Test default completed is False

- [X] T024 Create `tests/test_models.py` with TaskRepository tests
  - Test add creates task with unique ID
  - Test get_all returns sorted tasks
  - Test get_by_id returns task or None
  - Test update modifies description
  - Test update returns None for invalid ID
  - Test delete returns True for valid ID
  - Test delete returns False for invalid ID
  - Test toggle_complete flips status
  - Test toggle_complete returns None for invalid ID
  - Test count returns correct number

---

## Phase 11: Integration Test

**Purpose**: End-to-end validation of complete workflow

- [X] T025 Create `tests/test_integration.py` for complete user workflow
  - Add multiple tasks
  - View tasks and verify display
  - Update a task
  - Toggle task completion
  - Delete a task
  - Verify remaining tasks unaffected

---

## Dependencies & Execution Order

### Phase Dependencies

- **Setup (Phase 1)**: No dependencies - can start immediately
- **Foundation (Phase 2)**: Depends on Setup completion - BLOCKS all user stories
- **CLI Infrastructure (Phase 3)**: Depends on Foundation completion - BLOCKS features
- **User Stories (Phases 4-8)**: All depend on CLI Infrastructure completion
  - Can proceed in parallel (different functions)
- **Entry Point (Phase 9)**: Depends on all feature phases complete
- **Tests (Phases 10-11)**: Can run in parallel with implementation or after

### Execution Order

1. Complete Phase 1: Setup
2. Complete Phase 2: Foundation (CRITICAL - blocks all stories)
3. Complete Phase 3: CLI Infrastructure (blocks features)
4. Complete Phases 4-8 in any order (can parallelize)
5. Complete Phase 9: Entry Point (after all features)
6. Complete Phases 10-11: Tests

### Parallel Opportunities

- Phases 1, 10, 11 can start immediately (no dependencies)
- T004 and T005 can run in parallel
- T006-T010 can run in parallel
- T011-T020 can run in parallel (different CLI functions)
- Tests in T012, T014, T016, T018, T020 can run in parallel
- Model tests (T023, T024) can run in parallel with CLI tests

---

## Implementation Notes

### File Structure Reference

```
todo_console_app/
├── __init__.py        # T001
├── models.py          # T004, T005
├── cli.py             # T006-T010, T011, T013, T015, T017, T019, T022
└── main.py            # T021

tests/
├── __init__.py        # T002, T003
├── test_models.py     # T023, T024
├── test_cli.py        # T012, T014, T016, T018, T020
└── test_integration.py # T025
```

### Specification References

- **FR-001**: Task creation → T004, T005, T011
- **FR-002**: Task display → T010, T013
- **FR-003**: Task update → T005, T015
- **FR-004**: Task delete → T005, T017
- **FR-005**: Toggle complete → T005, T019
- **FR-006**: ID validation → T008, T015, T017, T019
- **FR-007**: Description validation → T004, T009
- **FR-008**: Empty list message → T010

### Key Entities

- **Task**: dataclass with `id`, `description`, `completed` (data-model.md)
- **TaskRepository**: class with CRUD operations (data-model.md)
