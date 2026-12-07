from datetime import datetime
from task_manager.validation import validate_task_title, validate_task_description, validate_due_date

# Define tasks list
tasks = []

# Each task is a dictionary:
# {"title": str, "description": str, "due_date": "YYYY-MM-DD", "completed": bool}

# Implement add_task function
def add_task(title, description, due_date):
    if not validate_task_title(title):
        print("Error: Title cannot be empty.")
        return False
    if not validate_task_description(description):
        print("Error: Description must be text.")
        return False
    if not validate_due_date(due_date):
        print("Error: Due date must be in YYYY-MM-DD format.")
        return False
    tasks.append({
        "title": title.strip(),
        "description": description.strip(),
        "due_date": due_date,
        "completed": False
    })
    print("Task added successfully!")
    return True

# Implement mark_task_as_complete function
def mark_task_as_complete(index, tasks=tasks):
    if not isinstance(index, int) or not (0 <= index < len(tasks)):
        print("Error: Invalid task number.")
        return False
    tasks[index]["completed"] = True
    print("Task marked as complete!")
    return True

# Implement view_pending_tasks function
def view_pending_tasks(tasks=tasks):
    pending = [(i, t) for i, t in enumerate(tasks) if not t["completed"]]
    if not pending:
        print("No pending tasks.")
        return
    for i, t in pending:
        print(f"{i + 1}. {t['title']} (due {t['due_date']}) - {t['description']}")

# Implement calculate_progress function
def calculate_progress(tasks=tasks):
    if not tasks:
        return 0.0
    completed = sum(1 for t in tasks if t["completed"])
    return round(completed / len(tasks) * 100, 1)