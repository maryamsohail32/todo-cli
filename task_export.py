"""Export todo-cli tasks to shareable text formats."""

import csv
import io


def _completed(task):
    return bool(task.get("completed", task.get("done", False)))


def to_markdown(tasks):
    """Render tasks as a Markdown checklist."""
    lines = ["# Tasks", ""]
    for task in tasks:
        box = "x" if _completed(task) else " "
        lines.append(f"- [{box}] {task.get('title', '').strip()}")
    return "\n".join(lines) + "\n"


def to_csv(tasks):
    """Render tasks as CSV with a title,completed header."""
    buffer = io.StringIO()
    writer = csv.writer(buffer)
    writer.writerow(["title", "completed"])
    for task in tasks:
        writer.writerow([task.get("title", ""), str(_completed(task)).lower()])
    return buffer.getvalue()
