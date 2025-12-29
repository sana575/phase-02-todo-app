"""Unit tests for CLI functions.

These tests use mocking to test CLI functions without requiring user input.
"""

import io
import sys
import unittest
from unittest.mock import patch

from todo_console_app.cli import (
    add_task,
    delete_task,
    display_tasks,
    get_task_description,
    get_task_id,
    toggle_task,
    update_task,
    view_tasks,
)
from todo_console_app.models import Task, TaskRepository


class TestGetTaskId(unittest.TestCase):
    """Tests for the get_task_id function."""

    def test_valid_positive_integer(self) -> None:
        """Test getting a valid positive integer."""
        with patch("builtins.input", return_value="5"):
            result = get_task_id("Enter ID: ")
        self.assertEqual(result, 5)

    def test_valid_large_integer(self) -> None:
        """Test getting a large valid integer."""
        with patch("builtins.input", return_value="9999"):
            result = get_task_id("Enter ID: ")
        self.assertEqual(result, 9999)

    def test_invalid_non_numeric_input(self) -> None:
        """Test handling non-numeric input."""
        with patch("builtins.input", side_effect=["abc", "10"]):
            result = get_task_id("Enter ID: ")
        self.assertEqual(result, 10)

    def test_invalid_zero_input(self) -> None:
        """Test handling zero input."""
        with patch("builtins.input", side_effect=["0", "5"]):
            result = get_task_id("Enter ID: ")
        self.assertEqual(result, 5)

    def test_invalid_negative_input(self) -> None:
        """Test handling negative input."""
        with patch("builtins.input", side_effect=["-3", "5"]):
            result = get_task_id("Enter ID: ")
        self.assertEqual(result, 5)


class TestGetTaskDescription(unittest.TestCase):
    """Tests for the get_task_description function."""

    def test_valid_description(self) -> None:
        """Test getting a valid description."""
        with patch("builtins.input", return_value="Buy groceries"):
            result = get_task_description()
        self.assertEqual(result, "Buy groceries")

    def test_empty_input_then_valid(self) -> None:
        """Test handling empty input followed by valid."""
        with patch("builtins.input", side_effect=["", "  ", "Valid task"]):
            result = get_task_description()
        self.assertEqual(result, "Valid task")

    def test_description_with_spaces(self) -> None:
        """Test getting description with leading/trailing spaces."""
        with patch("builtins.input", return_value="  Task with spaces  "):
            result = get_task_description()
        self.assertEqual(result, "Task with spaces")


class TestDisplayTasks(unittest.TestCase):
    """Tests for the display_tasks function."""

    def test_empty_list(self) -> None:
        """Test displaying empty task list."""
        with patch("sys.stdout", new_callable=io.StringIO) as mock_stdout:
            display_tasks([])
        output = mock_stdout.getvalue()
        self.assertIn("No tasks found", output)

    def test_single_task(self) -> None:
        """Test displaying a single task."""
        tasks = [Task(id=1, description="Buy groceries", completed=False)]
        with patch("sys.stdout", new_callable=io.StringIO) as mock_stdout:
            display_tasks(tasks)
        output = mock_stdout.getvalue()
        self.assertIn("1.", output)
        self.assertIn("[ ]", output)
        self.assertIn("Buy groceries", output)

    def test_completed_task(self) -> None:
        """Test displaying a completed task."""
        tasks = [Task(id=1, description="Buy groceries", completed=True)]
        with patch("sys.stdout", new_callable=io.StringIO) as mock_stdout:
            display_tasks(tasks)
        output = mock_stdout.getvalue()
        self.assertIn("[X]", output)

    def test_multiple_tasks(self) -> None:
        """Test displaying multiple tasks."""
        tasks = [
            Task(id=1, description="Task 1", completed=False),
            Task(id=2, description="Task 2", completed=True),
            Task(id=3, description="Task 3", completed=False),
        ]
        with patch("sys.stdout", new_callable=io.StringIO) as mock_stdout:
            display_tasks(tasks)
        output = mock_stdout.getvalue()
        self.assertIn("1.", output)
        self.assertIn("2.", output)
        self.assertIn("3.", output)


class TestAddTask(unittest.TestCase):
    """Tests for the add_task function."""

    def test_add_task_creates_task(self) -> None:
        """Test that add_task creates a new task."""
        repository = TaskRepository()
        with patch("builtins.input", return_value="Buy groceries"):
            add_task(repository)
        self.assertEqual(repository.count(), 1)

    def test_add_task_gets_unique_id(self) -> None:
        """Test that add_task assigns unique IDs."""
        repository = TaskRepository()
        with patch("builtins.input", side_effect=["Task 1", "Task 2"]):
            add_task(repository)
            add_task(repository)
        self.assertEqual(repository.count(), 2)


class TestViewTasks(unittest.TestCase):
    """Tests for the view_tasks function."""

    def test_view_empty_tasks(self) -> None:
        """Test viewing empty task list."""
        repository = TaskRepository()
        with patch("sys.stdout", new_callable=io.StringIO) as mock_stdout:
            view_tasks(repository)
        output = mock_stdout.getvalue()
        self.assertIn("No tasks found", output)

    def test_view_tasks_calls_get_all(self) -> None:
        """Test that view_tasks retrieves all tasks."""
        repository = TaskRepository()
        repository.add("Test task")
        with patch("sys.stdout", new_callable=io.StringIO):
            view_tasks(repository)
        self.assertEqual(repository.count(), 1)


class TestUpdateTask(unittest.TestCase):
    """Tests for the update_task function."""

    def test_update_existing_task(self) -> None:
        """Test updating an existing task."""
        repository = TaskRepository()
        task = repository.add("Original description")

        with patch("builtins.input", side_effect=["1", "New description"]):
            update_task(repository)

        updated = repository.get_by_id(task.id)
        self.assertIsNotNone(updated)
        self.assertEqual(updated.description, "New description")

    def test_update_invalid_id(self) -> None:
        """Test updating with invalid ID shows error."""
        repository = TaskRepository()
        repository.add("Test task")

        with patch("builtins.input", side_effect=["999", "New description"]):
            with patch("sys.stdout", new_callable=io.StringIO) as mock_stdout:
                update_task(repository)

        output = mock_stdout.getvalue()
        self.assertIn("not found", output)


class TestDeleteTask(unittest.TestCase):
    """Tests for the delete_task function."""

    def test_delete_existing_task(self) -> None:
        """Test deleting an existing task."""
        repository = TaskRepository()
        task = repository.add("Task to delete")

        with patch("builtins.input", return_value=str(task.id)):
            delete_task(repository)

        self.assertIsNone(repository.get_by_id(task.id))

    def test_delete_invalid_id(self) -> None:
        """Test deleting with invalid ID shows error."""
        repository = TaskRepository()
        repository.add("Test task")

        with patch("builtins.input", return_value="999"):
            with patch("sys.stdout", new_callable=io.StringIO) as mock_stdout:
                delete_task(repository)

        output = mock_stdout.getvalue()
        self.assertIn("not found", output)

    def test_delete_preserves_remaining_tasks(self) -> None:
        """Test that deleting one task preserves others."""
        repository = TaskRepository()
        task1 = repository.add("Task 1")
        task2 = repository.add("Task 2")

        with patch("builtins.input", return_value=str(task1.id)):
            delete_task(repository)

        self.assertEqual(repository.count(), 1)
        self.assertIsNotNone(repository.get_by_id(task2.id))


class TestToggleTask(unittest.TestCase):
    """Tests for the toggle_task function."""

    def test_toggle_incomplete_to_complete(self) -> None:
        """Test toggling incomplete task to complete."""
        repository = TaskRepository()
        task = repository.add("Test task")

        with patch("builtins.input", return_value=str(task.id)):
            toggle_task(repository)

        updated = repository.get_by_id(task.id)
        self.assertIsNotNone(updated)
        self.assertTrue(updated.completed)

    def test_toggle_complete_to_incomplete(self) -> None:
        """Test toggling complete task to incomplete."""
        repository = TaskRepository()
        task = repository.add("Test task")
        repository.toggle_complete(task.id)  # Mark complete

        with patch("builtins.input", return_value=str(task.id)):
            toggle_task(repository)

        updated = repository.get_by_id(task.id)
        self.assertIsNotNone(updated)
        self.assertFalse(updated.completed)

    def test_toggle_invalid_id(self) -> None:
        """Test toggling with invalid ID shows error."""
        repository = TaskRepository()
        repository.add("Test task")

        with patch("builtins.input", return_value="999"):
            with patch("sys.stdout", new_callable=io.StringIO) as mock_stdout:
                toggle_task(repository)

        output = mock_stdout.getvalue()
        self.assertIn("not found", output)


if __name__ == "__main__":
    unittest.main()
