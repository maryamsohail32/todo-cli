"""Tests for summarize_tasks in task_summary.py."""

from task_summary import summarize_tasks


def test_empty_list_returns_zeros():
    assert summarize_tasks([]) == {
        "total": 0,
        "done": 0,
        "pending": 0,
        "completion_percent": 0.0,
    }


def test_mixed_done_and_pending():
    tasks = [
        {"title": "a", "done": True},
        {"title": "b", "done": False},
        {"title": "c"},
    ]
    assert summarize_tasks(tasks) == {
        "total": 3,
        "done": 1,
        "pending": 2,
        "completion_percent": 33.3,
    }


def test_all_done_is_100_percent():
    tasks = [{"done": True}, {"done": True}]
    summary = summarize_tasks(tasks)
    assert summary["pending"] == 0
    assert summary["completion_percent"] == 100.0
