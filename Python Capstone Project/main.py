from task_manager import (
    add_task,
    view_tasks,
    update_task,
    delete_task,
    search_task
)

from analytics import analyze_tasks


def main():

    while True:

        print("\n================================")
        print(" TASK AND PRODUCTIVITY TRACKER")
        print("================================")

        print("1. Add New Task")
        print("2. View All Tasks")
        print("3. Update Task")
        print("4. Delete Task")
        print("5. Search Task")
        print("6. Productivity Analysis")
        print("7. Exit")

        choice = input("\nEnter your choice: ").strip()

        if choice == "1":
            add_task()

        elif choice == "2":
            view_tasks()

        elif choice == "3":
            update_task()

        elif choice == "4":
            delete_task()

        elif choice == "5":
            search_task()

        elif choice == "6":
            analyze_tasks()

        elif choice == "7":
            print("Thank you for using the application!")
            break

        else:
            print("Invalid choice. Please try again.")


if __name__ == "__main__":
    main()
