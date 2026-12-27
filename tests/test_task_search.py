from task_search import filter_by_status, pending_first, search_tasks

TASKS = [
    {"title": "Buy Milk", "completed": False},
    {"title": "buy eggs", "completed": True},
    {"title": "Read book", "completed": False},
]


def test_search_is_case_insensitive():
    assert [t["title"] for t in search_tasks(TASKS, "BUY")] == ["Buy Milk", "buy eggs"]


def test_blank_search_returns_all_tasks():
    assert search_tasks(TASKS, "  ") == TASKS
    assert search_tasks(TASKS, None) == TASKS


def test_filter_by_status_uses_completed_key():
    assert [t["title"] for t in filter_by_status(TASKS, True)] == ["buy eggs"]
    assert len(filter_by_status(TASKS, False)) == 2


def test_filter_accepts_legacy_done_key():
    legacy = [{"title": "Old", "done": True}]
    assert filter_by_status(legacy, True) == legacy


def test_pending_first_is_stable():
    assert [t["title"] for t in pending_first(TASKS)] == ["Buy Milk", "Read book", "buy eggs"]
