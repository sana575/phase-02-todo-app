"""Unit tests for the Task dataclass and TaskRepository class."""

import unittest

from todo_console_app.models import Task, TaskRepository


class TestTask(unittest.TestCase):
    """Tests for the Task dataclass."""

    def test_valid_task_creation(self) -> None:
        """Test creating a task with valid values."""
        task = Task(id=1, description="Buy groceries")
        self.assertEqual(task.id, 1)
        self.assertEqual(task.description, "Buy groceries")
        self.assertFalse(task.completed)

    def test_task_with_completed_true(self) -> None:
        """Test creating a task with completed=True."""
        task = Task(id=1, description="Buy groceries", completed=True)
        self.assertTrue(task.completed)

    def test_empty_description_raises_value_error(self) -> None:
        """Test that empty description raises ValueError."""
        with self.assertRaises(ValueError) as cm:
            Task(id=1, description="")
        self.assertIn("cannot be empty", str(cm.exception))

    def test_description_exceeds_max_length_raises_value_error(self) -> None:
        """Test that description over 500 chars raises ValueError."""
        long_desc = "x" * 501
        with self.assertRaises(ValueError) as cm:
            Task(id=1, description=long_desc)
        self.assertIn("cannot exceed 500 characters", str(cm.exception))

    def test_negative_id_raises_value_error(self) -> None:
        """Test that negative ID raises ValueError."""
        with self.assertRaises(ValueError) as cm:
            Task(id=-1, description="Test task")
        self.assertIn("must be positive", str(cm.exception))

    def test_zero_id_raises_value_error(self) -> None:
        """Test that zero ID raises ValueError."""
        with self.assertRaises(ValueError) as cm:
            Task(id=0, description="Test task")
        self.assertIn("must be positive", str(cm.exception))

    def test_default_completed_is_false(self) -> None:
        """Test that completed defaults to False."""
        task = Task(id=1, description="Test task")
        self.assertFalse(task.completed)

    def test_to_dict(self) -> None:
        """Test the to_dict method."""
        task = Task(id=1, description="Buy groceries", completed=False)
        expected = {"id": 1, "description": "Buy groceries", "completed": False}
        self.assertEqual(task.to_dict(), expected)


class TestTaskRepository(unittest.TestCase):
    """Tests for the TaskRepository class."""

    def setUp(self) -> None:
        """Set up a fresh repository for each test."""
        self.repository = TaskRepository()

    def test_add_creates_task_with_unique_id(self) -> None:
        """Test that add creates tasks with sequential IDs."""
        task1 = self.repository.add("Task 1")
        task2 = self.repository.add("Task 2")
        task3 = self.repository.add("Task 3")

        self.assertEqual(task1.id, 1)
        self.assertEqual(task2.id, 2)
        self.assertEqual(task3.id, 3)

    def test_add_returns_task_with_correct_description(self) -> None:
        """Test that add returns task with correct description."""
        task = self.repository.add("Buy groceries")
        self.assertEqual(task.description, "Buy groceries")

    def test_get_all_returns_sorted_tasks(self) -> None:
        """Test that get_all returns tasks sorted by ID."""
        self.repository.add("Third task")
        self.repository.add("First task")
        self.repository.add("Second task")

        tasks = self.repository.get_all()
        self.assertEqual(len(tasks), 3)
        self.assertEqual(tasks[0].description, "Third task")
        self.assertEqual(tasks[1].description, "First task")
        self.assertEqual(tasks[2].description, "Second task")

    def test_get_by_id_returns_task(self) -> None:
        """Test get_by_id returns task when found."""
        added = self.repository.add("Test task")
        retrieved = self.repository.get_by_id(added.id)
        self.assertIsNotNone(retrieved)
        self.assertEqual(retrieved.description, "Test task")

    def test_get_by_id_returns_none_for_invalid_id(self) -> None:
        """Test get_by_id returns None when not found."""
        result = self.repository.get_by_id(999)
        self.assertIsNone(result)

    def test_update_modifies_description(self) -> None:
        """Test that update changes the task description."""
        added = self.repository.add("Original description")
        result = self.repository.update(added.id, "New description")

        self.assertIsNotNone(result)
        self.assertEqual(result.description, "New description")

    def test_update_returns_none_for_invalid_id(self) -> None:
        """Test that update returns None for invalid ID."""
        result = self.repository.update(999, "New description")
        self.assertIsNone(result)

    def test_delete_returns_true_for_valid_id(self) -> None:
        """Test that delete returns True when successful."""
        added = self.repository.add("Task to delete")
        result = self.repository.delete(added.id)
        self.assertTrue(result)

    def test_delete_returns_false_for_invalid_id(self) -> None:
        """Test that delete returns False when not found."""
        result = self.repository.delete(999)
        self.assertFalse(result)

    def test_delete_removes_task(self) -> None:
        """Test that delete actually removes the task."""
        added = self.repository.add("Task to delete")
        self.repository.delete(added.id)
        self.assertIsNone(self.repository.get_by_id(added.id))

    def test_toggle_complete_flips_status(self) -> None:
        """Test that toggle_complete flips completion status."""
        added = self.repository.add("Test task")

        # Initially not completed
        self.assertFalse(added.completed)

        # Toggle to complete
        result = self.repository.toggle_complete(added.id)
        self.assertIsNotNone(result)
        self.assertTrue(result.completed)

        # Toggle back to incomplete
        result = self.repository.toggle_complete(added.id)
        self.assertIsNotNone(result)
        self.assertFalse(result.completed)

    def test_toggle_complete_returns_none_for_invalid_id(self) -> None:
        """Test that toggle_complete returns None for invalid ID."""
        result = self.repository.toggle_complete(999)
        self.assertIsNone(result)

    def test_count_returns_correct_number(self) -> None:
        """Test that count returns the correct number of tasks."""
        self.assertEqual(self.repository.count(), 0)

        self.repository.add("Task 1")
        self.assertEqual(self.repository.count(), 1)

        self.repository.add("Task 2")
        self.assertEqual(self.repository.count(), 2)

        self.repository.delete(1)
        self.assertEqual(self.repository.count(), 1)

    def test_clear_resets_repository(self) -> None:
        """Test that clear resets the repository."""
        self.repository.add("Task 1")
        self.repository.add("Task 2")
        self.assertEqual(self.repository.count(), 2)

        self.repository.clear()
        self.assertEqual(self.repository.count(), 0)
        # Next ID should reset to 1
        task = self.repository.add("New task")
        self.assertEqual(task.id, 1)

    def test_ids_not_reused_after_deletion(self) -> None:
        """Test that IDs are not reused after task deletion."""
        task1 = self.repository.add("Task 1")
        task2 = self.repository.add("Task 2")

        self.repository.delete(task1.id)

        # Adding new task should get ID 3, not reuse 1
        task3 = self.repository.add("Task 3")
        self.assertEqual(task3.id, 3)
        self.assertEqual(task2.id, 2)


if __name__ == "__main__":
    unittest.main()
