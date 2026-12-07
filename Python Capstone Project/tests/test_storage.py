import sys
import unittest
import tempfile

from pathlib import Path
from unittest.mock import patch

# Tell Python where the main project folder is
PROJECT_DIR = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PROJECT_DIR))

import storage


class TestStorage(unittest.TestCase):

    def setUp(self):
        self.temp_dir = tempfile.TemporaryDirectory()

        self.data_dir = Path(self.temp_dir.name) / "data"
        self.tasks_file = self.data_dir / "tasks.csv"

    def tearDown(self):
        self.temp_dir.cleanup()

    def test_save_and_load_tasks(self):

        sample_tasks = [
            {
                "task_id": "1",
                "title": "Python Assignment",
                "description": "Complete homework",
                "category": "Academic",
                "priority": "High",
                "due_date": "2026-12-15",
                "status": "Pending",
                "created_date": "2026-12-07"
            }
        ]

        with patch.object(storage, "DATA_DIR", self.data_dir):
            with patch.object(storage, "TASKS_FILE", self.tasks_file):

                storage.save_tasks(sample_tasks)
                result = storage.load_tasks()

                self.assertEqual(result, sample_tasks)

    def test_missing_file(self):

        with patch.object(storage, "DATA_DIR", self.data_dir):
            with patch.object(storage, "TASKS_FILE", self.tasks_file):

                result = storage.load_tasks()

                self.assertEqual(result, [])

    def test_empty_file(self):

        self.data_dir.mkdir(parents=True, exist_ok=True)
        self.tasks_file.write_text("", encoding="utf-8")

        with patch.object(storage, "DATA_DIR", self.data_dir):
            with patch.object(storage, "TASKS_FILE", self.tasks_file):

                result = storage.load_tasks()

                self.assertEqual(result, [])


if __name__ == "__main__":
    unittest.main()
