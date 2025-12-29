# Console-Based Todo Application

A simple, in-memory Python console application for task management. Built using Spec-Driven Development (SDD) methodology.

## Features

- **Add Tasks** - Create new tasks with unique IDs
- **View Tasks** - Display all tasks with completion status
- **Update Tasks** - Modify task descriptions
- **Delete Tasks** - Remove tasks from the list
- **Toggle Complete** - Mark tasks as complete/incomplete

## Getting Started

### Prerequisites

- Python 3.10 or higher
- No external dependencies required

### Installation

```bash
# Clone the repository
git clone https://github.com/sana575/Console-Base-Todo-App.git
cd Console-Base-Todo-App
```

### Running the Application

```bash
cd todo_console_app
python main.py
```

### Usage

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

Enter your choice (1-6): 2

=== Your Tasks ===
1. [X] Buy groceries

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

## Running Tests

```bash
# Run all tests
cd Console-Base-Todo-App
python -m unittest discover -s tests -v
```

**Test Results**: 57 tests passing
- 20 model tests
- 21 CLI tests
- 16 integration tests

## Project Structure

```
Console-Base-Todo-App/
├── todo_console_app/
│   ├── __init__.py       # Package documentation
│   ├── models.py         # Task dataclass and TaskRepository
│   ├── cli.py            # Menu system and CLI functions
│   └── main.py           # Application entry point
├── tests/
│   ├── __init__.py       # Test package
│   ├── test_models.py    # Model unit tests
│   ├── test_cli.py       # CLI function tests
│   └── test_integration.py # End-to-end tests
├── specs/                # SDD artifacts
│   └── 001-todo-console-app/
│       ├── spec.md       # Feature specification
│       ├── plan.md       # Technical plan
│       ├── tasks.md      # Implementation tasks
│       ├── data-model.md # Data model documentation
│       └── quickstart.md # Setup guide
└── README.md
```

## Tech Stack

- **Language**: Python 3.10+
- **Framework**: Standard library only (no external dependencies)
- **Storage**: In-memory (ephemeral)
- **Testing**: Python unittest

## Methodology

This project was built using **Spec-Driven Development (SDD)**:

1. **Constitution** - Project principles and constraints
2. **Specification** - User stories and requirements
3. **Plan** - Technical architecture and design
4. **Tasks** - Atomic implementation steps
5. **Implementation** - Code execution
6. **Verification** - Test-driven validation

See `specs/001-todo-console-app/` for all SDD artifacts.

## Phases

This is **Phase I** of the Evolution of Todo project:

| Phase | Features |
|-------|----------|
| **I - Foundation** | In-memory console app, basic CRUD |
| **II - Intelligence** | AI-powered categorization (planned) |
| **III - Collaboration** | User accounts, sharing (planned) |
| **IV - Scale** | Database, containers (planned) |
| **V - Distribution** | Event-driven, microservices (planned) |

## Limitations (Phase I)

- Data persists only during application runtime
- No ability to save/load tasks
- Single user only
- No task categories or tags
- No sorting or filtering

## License

MIT License

---

Built with Spec-Driven Development methodology using Claude Code.
