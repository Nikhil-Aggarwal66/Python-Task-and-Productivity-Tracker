from datetime import datetime
from storage import load_tasks, save_tasks

# Available choices
CATEGORIES = ["Academic", "Personal", "Learning", "Project"]
PRIORITIES = ["High", "Medium", "Low"]
STATUSES = ["Pending", "In Progress", "Completed"]


# Function to select a valid option
def get_choice(prompt, options):

    while True:
        print("\nAvailable options:")

        for i, option in enumerate(options, start=1):
            print(f"{i}. {option}")

        choice = input(prompt).strip()

        if choice.isdigit():
            number = int(choice)

            if 1 <= number <= len(options):
                return options[number - 1]

        print("Invalid choice. Please try again.")


# Function to enter a valid date
def get_date(prompt):

    while True:
        date = input(prompt).strip()

        try:
            datetime.strptime(date, "%Y-%m-%d")
            return date

        except ValueError:
            print("Invalid date. Use YYYY-MM-DD format.")


# Function to find a task using its ID
def find_task(tasks, task_id):

    for task in tasks:
        if task["task_id"] == task_id:
            return task

    return None


# 1. Add a new task
def add_task():

    tasks = load_tasks()

    if tasks:
        task_id = max(int(task["task_id"]) for task in tasks) + 1
    else:
        task_id = 1

    print("\n--- ADD NEW TASK ---")

    title = input("Enter task title: ").strip()

    if not title:
        print("Task title cannot be empty.")
        return

    description = input("Enter task description: ").strip()

    category = get_choice("Select category number: ", CATEGORIES)

    priority = get_choice("Select priority number: ", PRIORITIES)

    due_date = get_date("Enter due date (YYYY-MM-DD): ")

    status = get_choice("Select task status number: ", STATUSES)

    created_date = datetime.now().strftime("%Y-%m-%d")

    new_task = {
        "task_id": str(task_id),
        "title": title,
        "description": description,
        "category": category,
        "priority": priority,
        "due_date": due_date,
        "status": status,
        "created_date": created_date
    }

    tasks.append(new_task)

    save_tasks(tasks)

    print("Task added successfully!")
    print("Your Task ID is:", task_id)


# 2. View all tasks
def view_tasks():

    tasks = load_tasks()

    print("\n--- ALL TASKS ---")

    if not tasks:
        print("No tasks found.")
        return

    for task in tasks:

        print("\nTask ID:", task["task_id"])
        print("Title:", task["title"])
        print("Description:", task["description"])
        print("Category:", task["category"])
        print("Priority:", task["priority"])
        print("Due Date:", task["due_date"])
        print("Status:", task["status"])
        print("Created Date:", task["created_date"])
        print("-" * 35)


# 3. Update an existing task
def update_task():

    tasks = load_tasks()

    print("\n--- UPDATE TASK ---")

    if not tasks:
        print("No tasks available to update.")
        return

    task_id = input("Enter the Task ID to update: ").strip()

    task = find_task(tasks, task_id)

    if task is None:
        print("Task not found.")
        return

    print("Leave the title or description blank to keep the old value.")

    new_title = input("Enter new title: ").strip()

    if new_title:
        task["title"] = new_title

    new_description = input("Enter new description: ").strip()

    if new_description:
        task["description"] = new_description

    task["category"] = get_choice(
        "Select new category number: ", CATEGORIES
    )

    task["priority"] = get_choice(
        "Select new priority number: ", PRIORITIES
    )

    task["status"] = get_choice(
        "Select new status number: ", STATUSES
    )

    new_due_date = input(
        "Enter new due date (YYYY-MM-DD), or press Enter to keep old: "
    ).strip()

    if new_due_date:
        try:
            datetime.strptime(new_due_date, "%Y-%m-%d")
            task["due_date"] = new_due_date

        except ValueError:
            print("Invalid date. Keeping the old due date.")

    save_tasks(tasks)

    print("Task updated successfully!")


# 4. Delete an existing task
def delete_task():

    tasks = load_tasks()

    print("\n--- DELETE TASK ---")

    if not tasks:
        print("No tasks available to delete.")
        return

    task_id = input("Enter the Task ID to delete: ").strip()

    task = find_task(tasks, task_id)

    if task is None:
        print("Task not found.")
        return

    print("Task:", task["title"])

    confirm = input("Are you sure you want to delete it? (yes/no): ")
    confirm = confirm.strip().lower()

    if confirm == "yes":

        tasks.remove(task)

        save_tasks(tasks)

        print("Task deleted successfully!")

    else:
        print("Deletion cancelled.")


# 5. Search for a task
def search_task():

    tasks = load_tasks()

    print("\n--- SEARCH TASK ---")

    if not tasks:
        print("No tasks available to search.")
        return

    keyword = input(
        "Enter Task ID or task title: "
    ).strip().lower()

    found_tasks = []

    for task in tasks:

        if (keyword == task["task_id"]
                or keyword in task["title"].lower()):

            found_tasks.append(task)

    if found_tasks:

        print("\nSearch Results:")

        for task in found_tasks:

            print("\nTask ID:", task["task_id"])
            print("Title:", task["title"])
            print("Category:", task["category"])
            print("Priority:", task["priority"])
            print("Status:", task["status"])

    else:
        print("No matching task found.")
