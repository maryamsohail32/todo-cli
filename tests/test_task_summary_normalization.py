"""Normalization cases for summarize_tasks."""

from task_summary import summarize_tasks


def test_priority_is_case_insensitive():
    result = summarize_tasks([
        {"title": "A", "done": True, "priority": "HIGH"},
        {"title": "B", "done": False, "priority": "Low"},
    ])
    assert result["by_priority"] == {"high": 1, "medium": 0, "low": 1}


def test_all_done_gives_full_completion():
    result = summarize_tasks([
        {"title": "A", "done": True},
        {"title": "B", "done": True},
    ])
    assert result["pending"] == 0
    assert result["completion_rate"] == 1.0


def test_missing_done_counts_as_pending():
    result = summarize_tasks([{"title": "A", "priority": "high"}])
    assert result["done"] == 0
    assert result["pending"] == 1
