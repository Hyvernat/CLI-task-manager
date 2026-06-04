import os
import unittest
import tempfile

os.environ["TASKS_FILE_PATH"] = os.path.join(tempfile.gettempdir(), "test_tasks.json")

from task_manager.core import add_task, load_tasks, delete_task, save_tasks


class TestTaskManager(unittest.TestCase):

    def setUp(self):
        """Reset tasks before each test."""
        save_tasks([])

    def test_add_task(self):
        task = add_task("Write unit tests", "high")
        self.assertEqual(task["description"], "Write unit tests")
        self.assertEqual(task["priority"], "high")
        self.assertEqual(task["id"], 1)
        self.assertFalse(task["done"])

    def test_add_multiple_tasks_increments_id(self):
        t1 = add_task("Task one", "low")
        t2 = add_task("Task two", "medium")
        self.assertEqual(t1["id"], 1)
        self.assertEqual(t2["id"], 2)

    def test_add_task_invalid_priority(self):
        with self.assertRaises(ValueError):
            add_task("Bad priority task", "urgent")

    def test_delete_task(self):
        add_task("Task to delete", "medium")
        result = delete_task(1)
        self.assertTrue(result)
        tasks = load_tasks()
        self.assertEqual(len(tasks), 0)

    def test_delete_nonexistent_task(self):
        result = delete_task(999)
        self.assertFalse(result)

    def test_tasks_persisted_in_file(self):
        add_task("Persisted task", "low")
        tasks = load_tasks()
        self.assertEqual(len(tasks), 1)
        self.assertEqual(tasks[0]["description"], "Persisted task")


if __name__ == "__main__":
    unittest.main()
