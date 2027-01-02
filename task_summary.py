"""Pure helpers for summarising todo-cli tasks."""

PRIORITIES = ("low", "medium", "high")


def _priority(task):
    priority = str(task.get("priority", "medium")).strip().lower()
    return priority if priority in PRIORITIES else "medium"


def summarize_tasks(tasks):
    done = sum(1 for task in tasks if task.get("done"))
    total = len(tasks)
    return {
        "total": total,
        "done": done,
        "pending": total - done,
        "completion_rate": round(done / total, 4) if total else 0.0,
        "by_priority": {p: sum(1 for t in tasks if _priority(t) == p) for p in PRIORITIES},
    }
