import csv
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent

DATA_DIR = BASE_DIR / "data"
TASKS_FILE = DATA_DIR / "tasks.csv"

FIELDNAMES = [
    "task_id",
    "title",
    "description",
    "category",
    "priority",
    "due_date",
    "status",
    "created_date"
]


# Load task records
def load_tasks():

    try:
        DATA_DIR.mkdir(exist_ok=True)

        if not TASKS_FILE.exists():
            print("No task file found. Starting with empty records.")
            return []

        with open(
            TASKS_FILE,
            "r",
            newline="",
            encoding="utf-8"
        ) as file:

            reader = csv.DictReader(file)
            return list(reader)

    except (OSError, csv.Error, UnicodeError) as error:
        print("Error while loading tasks:", error)
        return []


# Save task records
def save_tasks(tasks):

    try:
        DATA_DIR.mkdir(exist_ok=True)

        with open(
            TASKS_FILE,
            "w",
            newline="",
            encoding="utf-8"
        ) as file:

            writer = csv.DictWriter(
                file,
                fieldnames=FIELDNAMES
            )

            writer.writeheader()
            writer.writerows(tasks)

        print("Task records saved successfully!")
        return True

    except (OSError, csv.Error, UnicodeError) as error:
        print("Error while saving tasks:", error)
        return False
