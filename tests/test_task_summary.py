import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from task_summary import summarize_tasks


def test_summarize_empty_list():
    assert summarize_tasks([]) == {
        "total": 0,
        "done": 0,
        "pending": 0,
        "completion_rate": 0.0,
        "by_priority": {"low": 0, "medium": 0, "high": 0},
    }


def test_summarize_counts_status_and_priority():
    tasks = [
        {"task": "A", "done": True, "priority": "high"},
        {"task": "B", "done": False, "priority": "low"},
        {"task": "C", "done": False},
    ]
    summary = summarize_tasks(tasks)
    assert summary["total"] == 3
    assert summary["done"] == 1
    assert summary["pending"] == 2
    assert summary["completion_rate"] == 0.3333
    assert summary["by_priority"] == {"low": 1, "medium": 1, "high": 1}


def test_unknown_priority_counts_as_medium():
    summary = summarize_tasks([{"task": "A", "priority": "urgent"}])
    assert summary["by_priority"]["medium"] == 1
