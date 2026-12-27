"""Search and filtering helpers for todo-cli tasks.

Tasks are plain dictionaries, matching the JSON storage format used by
todo.py (for example: {"title": "Buy milk", "completed": False}).
The older "done" key is also accepted so existing task files keep working.
"""


def _is_completed(task):
    return bool(task.get("completed", task.get("done", False)))


def search_tasks(tasks, query):
    """Return tasks whose title contains *query*, case-insensitively.

    A blank query returns every task, so callers can treat an empty
    search box as "show all" instead of special-casing it.
    """
    needle = (query or "").strip().casefold()
    if not needle:
        return list(tasks)
    return [
        task for task in tasks
        if needle in str(task.get("title", "")).casefold()
    ]


def filter_by_status(tasks, done):
    """Return only completed (done=True) or pending (done=False) tasks."""
    return [task for task in tasks if _is_completed(task) is done]


def pending_first(tasks):
    """Return tasks with pending items first, preserving original order."""
    return sorted(tasks, key=_is_completed)
