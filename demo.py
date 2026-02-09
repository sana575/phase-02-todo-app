"""Demo script showing the todo app in action."""

from todo_console_app.cli import main_loop
from todo_console_app.models import TaskRepository


def demo():
    """Run a demo session with pre-populated tasks."""
    repository = TaskRepository()

    print("=== DEMO: Todo Application ===\n")

    # Add some tasks
    print("Adding tasks...")
    t1 = repository.add("Buy groceries")
    print(f"  -> Added: '{t1.description}' (ID: {t1.id})")

    t2 = repository.add("Walk the dog")
    print(f"  -> Added: '{t2.description}' (ID: {t2.id})")

    t3 = repository.add("Finish report")
    print(f"  -> Added: '{t3.description}' (ID: {t3.id})")

    # View all tasks
    print("\nViewing all tasks...")
    tasks = repository.get_all()
    for task in tasks:
        status = "[X]" if task.completed else "[ ]"
        print(f"  {task.id}. {status} {task.description}")

    # Toggle first task
    print("\nToggling task 1 to complete...")
    repository.toggle_complete(t1.id)
    print(f"  -> Task 1 is now complete")

    # Update second task
    print("\nUpdating task 2...")
    repository.update(t2.id, "Walk the cat instead")
    updated = repository.get_by_id(t2.id)
    print(f"  -> Task 2 is now: '{updated.description}'")

    # Delete third task
    print("\nDeleting task 3...")
    repository.delete(t3.id)
    print("  -> Task 3 deleted")

    # Final view
    print("\nFinal task list:")
    tasks = repository.get_all()
    if not tasks:
        print("  (no tasks remaining)")
    for task in tasks:
        status = "[X]" if task.completed else "[ ]"
        print(f"  {task.id}. {status} {task.description}")

    print("\n=== Demo Complete ===")
    print("\nTo run the interactive app:")
    print("  cd todo_console_app")
    print("  python main.py")


if __name__ == "__main__":
    demo()
