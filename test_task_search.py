"""Tests for the task_search helpers."""

from task_search import filter_by_status, pending_first, search_tasks

TASKS = [
	{"title": "Buy Milk", "done": False},
	{"title": "Read chapter 4", "done": True},
	{"title": "buy tickets", "done": True},
	{"title": 42, "done": False},
	"not a task",
]


def test_search_is_case_insensitive_and_trims_query():
	result = search_tasks(TASKS, "  BUY ")
	assert [task["title"] for task in result] == ["Buy Milk", "buy tickets"]


def test_blank_search_returns_every_entry():
	assert search_tasks(TASKS, "   ") == TASKS


def test_filter_by_status_ignores_malformed_entries():
	assert [task["title"] for task in filter_by_status(TASKS, done=False)] == ["Buy Milk", 42]
	assert [task["title"] for task in filter_by_status(TASKS, done=True)] == [
		"Read chapter 4",
		"buy tickets",
	]


def test_pending_first_is_stable_and_does_not_mutate_input():
	original = list(TASKS)
	result = pending_first(TASKS)
	titles = [task.get("title") if isinstance(task, dict) else task for task in result]
	assert titles == ["Buy Milk", 42, "Read chapter 4", "buy tickets", "not a task"]
	assert TASKS == original
