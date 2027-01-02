from task_summary import summarize_tasks


def test_padded_priority_is_counted_under_its_real_bucket():
    summary = summarize_tasks(
        [
            {"title": "Urgent", "priority": " High ", "done": False},
            {"title": "Later", "priority": " low", "done": True},
        ]
    )
    assert summary["by_priority"] == {"low": 1, "medium": 0, "high": 1}
    assert summary["done"] == 1
    assert summary["pending"] == 1


def test_unknown_priority_still_falls_back_to_medium():
    summary = summarize_tasks([{"title": "Someday", "priority": " urgent "}])
    assert summary["by_priority"]["medium"] == 1
