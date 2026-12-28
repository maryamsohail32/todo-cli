"""Pure helpers for summarising todo-cli tasks."""

PRIORITIES = ("low", "medium", "high")


def summarize_tasks(tasks):
    """Return counts by status and priority for task dictionaries.

    Unknown or missing priorities are counted as medium, matching the
    default used when a task is added without a priority flag.
    """
    by_priority = {priority: 0 for priority in PRIORITIES}
    done = 0
    for task in tasks:
        if task.get("done"):
            done += 1
        priority = str(task.get("priority", "medium")).lower()
        if priority not in by_priority:
            priority = "medium"
        by_priority[priority] += 1
    total = len(tasks)
    return {
        "total": total,
        "done": done,
        "pending": total - done,
        "completion_rate": round(done / total, 4) if total else 0.0,
        "by_priority": by_priority,
    }
