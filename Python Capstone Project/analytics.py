import pandas as pd
import matplotlib.pyplot as plt
from storage import TASKS_FILE


# Function to analyse task records
def analyze_tasks():

    # Check whether task file exists
    if not TASKS_FILE.exists():
        print("No task records found.")
        return

    # Read CSV file
    df = pd.read_csv(TASKS_FILE)

    # Check whether records are available
    if df.empty:
        print("No tasks available for analysis.")
        return

    # Calculate task statistics
    total_tasks = len(df)

    completed = len(df[df["status"] == "Completed"])
    pending = len(df[df["status"] == "Pending"])
    in_progress = len(df[df["status"] == "In Progress"])

    # Calculate completion percentage
    percentage = (completed / total_tasks) * 100

    # Display results
    print("\n===== PRODUCTIVITY ANALYSIS =====")

    print("Total Tasks:", total_tasks)
    print("Completed Tasks:", completed)
    print("Pending Tasks:", pending)
    print("In Progress Tasks:", in_progress)

    print("Completion Percentage:", round(percentage, 2), "%")

    # Count tasks by category
    category_counts = df["category"].value_counts()

    print("\nTasks by Category:")
    print(category_counts)

    # Create task status chart
    status_counts = df["status"].value_counts()

    plt.figure(figsize=(7, 5))

    status_counts.plot(
        kind="pie",
        autopct="%1.1f%%",
        startangle=90
    )

    plt.title("Task Status Distribution")
    plt.ylabel("")

    plt.savefig("charts/task_status_chart.png")
    plt.show()

    # Create category bar chart
    plt.figure(figsize=(7, 5))

    category_counts.plot(
        kind="bar"
    )

    plt.title("Tasks by Category")
    plt.xlabel("Category")
    plt.ylabel("Number of Tasks")

    plt.tight_layout()

    plt.savefig("charts/category_chart.png")
    plt.show()

    print("\nCharts saved successfully!")
