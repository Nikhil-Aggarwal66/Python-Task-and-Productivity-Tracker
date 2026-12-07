# Python-Task-and-Productivity-Tracker
The Python Task and Productivity Tracker is a simple Python-based application developed to help users manage their daily tasks and monitor their productivity.

## 1. Project Overview

The **Python Task and Productivity Tracker** is a simple Python-based application developed to help users manage their daily tasks and monitor their productivity.

The application allows users to add, view, update, delete and search tasks. It stores task information in CSV format so that records can be accessed later.

The project also aims to analyse task records using Pandas and create visual charts using Matplotlib.

## 2. Objectives

The main objectives of this project are:

- To develop a simple task management application using Python.
- To add, view, update and delete tasks.
- To search for tasks using their ID or title.
- To store task information in CSV files.
- To analyse task completion and productivity.
- To generate charts for better understanding of task records.
- To practise Python programming and file handling.

## 3. Technologies Used

| Technology         | Purpose                                              |
| ------------------ | ---------------------------------------------------- |
| Python             | Main programming language                            |
| CSV                | Storing task records                                 |
| Pandas             | Data analysis                                        |
| Matplotlib         | Data visualisation                                   |
| Google Colab       | Writing and testing code                             |
| Visual Studio Code | Organising project files and running the application |
| Git and GitHub     | Version control and project hosting                  |

## 5. Main Features

### Task Management

- Add new tasks.
- View all saved tasks.
- Update existing tasks.
- Delete tasks.
- Search tasks by ID or title.

### Task Information

Each task contains the following details:

- Task ID
- Title
- Description
- Category
- Priority
- Due Date
- Status
- Created Date

### Task Categories

- Academic
- Personal
- Learning
- Project

### Priority Levels

- High
- Medium
- Low

### Task Status

- Pending
- In Progress
- Completed

### Data Analysis

The planned analysis module will use Pandas to calculate task summaries and Matplotlib to generate productivity charts.

## 6. Installation and Requirements

Make sure Python is installed on your computer.

Install the required libraries by opening the terminal in the project folder and running:

```bash
pip install -r requirements.txt
```

The `requirements.txt` file contains:

```text
pandas
matplotlib
```

## 7. How to Run the Project

1. Open the project folder in Visual Studio Code.
2. Open the terminal.
3. Make sure the terminal is inside the main project folder.
4. Install the required libraries.
5. Run the application using:

```bash
python main.py
```

The application will display a menu through which users can manage their tasks.

## 8. Data Storage

Task information is stored in a CSV file named `tasks.csv` inside the `data` folder.

The CSV file helps preserve task records even after the application is closed.

## 9. Testing

The project will be tested to check:

- Whether tasks are saved correctly.
- Whether saved tasks can be loaded.
- Whether task updates work correctly.
- Whether deletion works correctly.
- Whether searching returns the correct results.
- Whether invalid inputs are handled properly.
- Whether analysis and charts are generated correctly.

## 10. Future Improvements

Some improvements that can be added in the future include:

- A graphical user interface.
- Task reminder functionality.
- Better productivity reports.
- Monthly and weekly task summaries.
- Exporting reports in PDF format.

## 11. Conclusion

The Python Task and Productivity Tracker is an academic project that provides practical experience with Python programming, functions, file handling, CSV storage, data analysis and visualisation.

It aims to provide a simple way to organise daily activities and understand personal productivity.

---

**Project:** Python Task and Productivity Tracker
**Course:** BCA (Artificial Intelligence and Data Science)
**Developed using:** Python
**Project Type:** Academic Capstone Project
