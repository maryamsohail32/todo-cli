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


def _read_task_id(prompt):
    try:
        return int(input(prompt).strip())
    except ValueError:
        print("Please enter a numeric task id.")
        return None


def main():
    """Interactive menu documented in the README (python Todo.py)."""
    while True:
        print("\n1. Add task")
        print("2. View tasks")
        print("3. Mark task complete")
        print("4. Delete task")
        print("5. Exit")
        choice = input("Choose an option (1-5): ").strip()
        if choice == "1":
            add_task(input("Task title: "))
        elif choice == "2":
            view_tasks()
        elif choice == "3":
            task_id = _read_task_id("Task id to complete: ")
            if task_id is not None:
                mark_complete(task_id)
        elif choice == "4":
            task_id = _read_task_id("Task id to delete: ")
            if task_id is not None:
                delete_task(task_id)
        elif choice == "5":
            print("Goodbye.")
            break
        else:
            print("Invalid choice; enter a number from 1 to 5.")


if __name__ == "__main__":
    main()
