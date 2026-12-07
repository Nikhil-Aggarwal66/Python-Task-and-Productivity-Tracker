import sys
import unittest
from pathlib import Path
from unittest.mock import patch

# Locate the main project folder
PROJECT_DIR = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PROJECT_DIR))

from task_manager import find_task, get_choice, get_date


class TestTaskManager(unittest.TestCase):

    def setUp(self):

        self.tasks = [
            {
                "task_id": "1",
                "title": "Python Assignment",
                "category": "Academic",
                "priority": "High",
                "status": "Pending"
            }
        ]

    # Test finding an existing task
    def test_find_existing_task(self):

        result = find_task(self.tasks, "1")

        self.assertEqual(result["title"], "Python Assignment")

    # Test searching for a missing task
    def test_find_missing_task(self):

        result = find_task(self.tasks, "99")

        self.assertIsNone(result)

    # Test invalid category followed by valid category
    def test_invalid_category(self):

        with patch("builtins.input", side_effect=["Invalid", "Academic"]):
            result = get_choice(
                "Choose category: ",
                ["Academic", "Personal", "Learning", "Project"]
            )

        self.assertEqual(result, "Academic")

    # Test invalid date followed by valid date
    def test_invalid_date(self):

        with patch("builtins.input", side_effect=["wrong-date", "2026-12-15"]):
            result = get_date("Enter date: ")

        self.assertEqual(result, "2026-12-15")


if __name__ == "__main__":
    unittest.main()
