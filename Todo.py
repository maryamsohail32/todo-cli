import json
import os


TASKS_FILE = "tasks.json"


def load_tasks():
    if not os.path.exists(TASKS_FILE):
        return []
    try:
        with open(TASKS_FILE, "r") as f:
            data = json.load(f)
    except (json.JSONDecodeError, OSError):
        # A corrupt or unreadable file should not crash every command;
        # treat it as empty so the user can start again.
        return []
    if not isinstance(data, list):
        return []
    return [t for t in data if isinstance(t, dict) and "id" in t and "title" in t]


def save_tasks(tasks):
    with open(TASKS_FILE, "w") as f:
        json.dump(tasks, f, indent=2)


def add_task(title):
    title = title.strip()
    if not title:
        print("Task title cannot be empty.")
        return
    tasks = load_tasks()
    task = {
        "id": max((t["id"] for t in tasks), default=0) + 1,
        "title": title,
        "completed": False
    }
    tasks.append(task)
    save_tasks(tasks)
    print(f"Task added: {title}")


def view_tasks():
    tasks = load_tasks()
    if not tasks:
        print("No tasks found.")
        return
    print("\n--- Your Tasks ---")
    for task in tasks:
        status = "[x]" if task.get("completed") else "[ ]"
        print(f"{task['id']}. {status} {task['title']}")
    print()


def mark_complete(task_id):
    tasks = load_tasks()
    for task in tasks:
        if task["id"] == task_id:
            task["completed"] = True
            save_tasks(tasks)
            print(f"Task {task_id} marked as complete.")
            return
    print(f"Task {task_id} not found.")


def delete_task(task_id):
    tasks = load_tasks()
    new_tasks = [t for t in tasks if t["id"] != task_id]
    if len(new_tasks) == len(tasks):
        print(f"Task {task_id} not found.")
        return
    save_tasks(new_tasks)
    print(f"Task {task_id} deleted.")
