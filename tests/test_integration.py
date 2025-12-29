"""Integration tests for the complete todo application workflow.

These tests simulate a complete user session to validate the
end-to-end functionality of the application.
"""

import unittest

from todo_console_app.models import TaskRepository


class TestCompleteWorkflow(unittest.TestCase):
    """Integration tests for the complete user workflow."""

    def setUp(self) -> None:
        """Set up a fresh repository for each test."""
        self.repository = TaskRepository()

    def test_add_and_view_tasks(self) -> None:
        """Test adding multiple tasks and viewing them."""
        # Add tasks
        task1 = self.repository.add("Buy groceries")
        task2 = self.repository.add("Walk the dog")
        task3 = self.repository.add("Finish report")

        # Verify all tasks are stored
        self.assertEqual(self.repository.count(), 3)

        # Verify tasks are retrievable
        tasks = self.repository.get_all()
        self.assertEqual(len(tasks), 3)
        self.assertEqual(tasks[0].description, "Buy groceries")
        self.assertEqual(tasks[1].description, "Walk the dog")
        self.assertEqual(tasks[2].description, "Finish report")

    def test_update_task(self) -> None:
        """Test updating a task's description."""
        task = self.repository.add("Original description")

        # Update the task
        result = self.repository.update(task.id, "Updated description")

        # Verify update
        self.assertIsNotNone(result)
        updated = self.repository.get_by_id(task.id)
        self.assertEqual(updated.description, "Updated description")

    def test_delete_task(self) -> None:
        """Test deleting a task."""
        task1 = self.repository.add("Task to keep")
        task2 = self.repository.add("Task to delete")

        # Delete one task
        result = self.repository.delete(task2.id)
        self.assertTrue(result)

        # Verify only one task remains
        self.assertEqual(self.repository.count(), 1)
        self.assertIsNotNone(self.repository.get_by_id(task1.id))
        self.assertIsNone(self.repository.get_by_id(task2.id))

    def test_toggle_completion(self) -> None:
        """Test toggling task completion status."""
        task = self.repository.add("Test task")

        # Initially not completed
        self.assertFalse(task.completed)

        # Toggle to complete
        result = self.repository.toggle_complete(task.id)
        self.assertIsNotNone(result)
        self.assertTrue(result.completed)

        # Toggle back to incomplete
        result = self.repository.toggle_complete(task.id)
        self.assertIsNotNone(result)
        self.assertFalse(result.completed)

    def test_complete_user_session(self) -> None:
        """Test a complete user session with all operations."""
        # 1. Start with empty list
        self.assertEqual(self.repository.count(), 0)

        # 2. Add tasks
        task1 = self.repository.add("Buy groceries")
        task2 = self.repository.add("Walk the dog")
        task3 = self.repository.add("Pay bills")
        self.assertEqual(self.repository.count(), 3)

        # 3. Toggle first task to complete
        self.repository.toggle_complete(task1.id)
        self.assertTrue(self.repository.get_by_id(task1.id).completed)
        self.assertFalse(self.repository.get_by_id(task2.id).completed)

        # 4. Update second task
        self.repository.update(task2.id, "Walk the cat instead")
        self.assertEqual(
            self.repository.get_by_id(task2.id).description, "Walk the cat instead"
        )

        # 5. Delete third task
        self.repository.delete(task3.id)
        self.assertEqual(self.repository.count(), 2)

        # 6. Verify final state
        tasks = self.repository.get_all()
        self.assertEqual(len(tasks), 2)
        self.assertTrue(tasks[0].completed)
        self.assertFalse(tasks[1].completed)

    def test_operations_on_nonexistent_task(self) -> None:
        """Test that operations on non-existent tasks fail gracefully."""
        # Update non-existent task
        result = self.repository.update(999, "Description")
        self.assertIsNone(result)

        # Delete non-existent task
        result = self.repository.delete(999)
        self.assertFalse(result)

        # Toggle non-existent task
        result = self.repository.toggle_complete(999)
        self.assertIsNone(result)

        # Get non-existent task
        result = self.repository.get_by_id(999)
        self.assertIsNone(result)

    def test_id_sequence_after_deletions(self) -> None:
        """Test that IDs are assigned sequentially even with deletions."""
        task1 = self.repository.add("Task 1")
        task2 = self.repository.add("Task 2")
        task3 = self.repository.add("Task 3")

        # Delete middle task
        self.repository.delete(task2.id)

        # Add new task - should get ID 4, not reuse 2
        task4 = self.repository.add("Task 4")
        self.assertEqual(task4.id, 4)

        # Verify all existing tasks
        tasks = self.repository.get_all()
        self.assertEqual(len(tasks), 3)
        self.assertEqual(tasks[0].id, 1)
        self.assertEqual(tasks[1].id, 3)
        self.assertEqual(tasks[2].id, 4)

    def test_multiple_toggles(self) -> None:
        """Test multiple toggles on the same task."""
        task = self.repository.add("Test task")

        # Toggle several times
        for i in range(5):
            self.repository.toggle_complete(task.id)
            # Refresh task from repository to get updated state
            task = self.repository.get_by_id(task.id)
            # After i+1 toggles: completed = True if (i+1) is odd
            expected = (i + 1) % 2 == 1
            self.assertEqual(task.completed, expected)

    def test_empty_description_rejected(self) -> None:
        """Test that empty descriptions are rejected at creation."""
        with self.assertRaises(ValueError):
            self.repository.add("")

    def test_long_description_rejected(self) -> None:
        """Test that descriptions over 500 chars are rejected."""
        long_desc = "x" * 501
        with self.assertRaises(ValueError):
            self.repository.add(long_desc)


if __name__ == "__main__":
    unittest.main()
