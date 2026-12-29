"""Tests for the task_search helpers."""

from task_search import filter_by_status, pending_first, search_tasks

TASKS = [
	{"title": "Buy Milk", "done": False},
	{"title": "Read chapter 4", "completed": True},
	{"title": "buy tickets", "done": True},
	{"title": 42, "done": False},
]


def test_search_is_case_insensitive_and_trims_query():
	result = search_tasks(TASKS, "  BUY ")
	assert [task["title"] for task in result] == ["Buy Milk", "buy tickets"]


def test_blank_search_returns_every_task():
	assert search_tasks(TASKS, "   ") == TASKS
	assert search_tasks(TASKS, None) == TASKS


def test_filter_by_status_accepts_done_and_completed_keys():
	assert [task["title"] for task in filter_by_status(TASKS, done=False)] == ["Buy Milk", 42]
	assert [task["title"] for task in filter_by_status(TASKS, done=True)] == [
		"Read chapter 4",
		"buy tickets",
	]


def test_pending_first_is_stable_and_does_not_mutate_input():
	original = list(TASKS)
	result = pending_first(TASKS)
	assert [task["title"] for task in result] == [
		"Buy Milk",
		42,
		"Read chapter 4",
		"buy tickets",
	]
	assert TASKS == original
