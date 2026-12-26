"""Tests for Todo.py. Run from the repo root: python -m pytest -q"""

import json
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

import Todo


def use_tmp_tasks(tmp_path, monkeypatch):
    path = tmp_path / "tasks.json"
    monkeypatch.setattr(Todo, "TASKS_FILE", str(path))
    return path


def test_missing_file_loads_as_empty(tmp_path, monkeypatch):
    use_tmp_tasks(tmp_path, monkeypatch)
    assert Todo.load_tasks() == []


def test_corrupt_file_loads_as_empty(tmp_path, monkeypatch):
    path = use_tmp_tasks(tmp_path, monkeypatch)
    path.write_text("{not json", encoding="utf-8")
    assert Todo.load_tasks() == []


def test_non_list_json_loads_as_empty(tmp_path, monkeypatch):
    path = use_tmp_tasks(tmp_path, monkeypatch)
    path.write_text(json.dumps({"id": 1}), encoding="utf-8")
    assert Todo.load_tasks() == []


def test_malformed_entries_are_skipped(tmp_path, monkeypatch):
    path = use_tmp_tasks(tmp_path, monkeypatch)
    path.write_text(json.dumps([{"id": 1, "title": "ok"}, {"nope": True}, "x"]), encoding="utf-8")
    assert Todo.load_tasks() == [{"id": 1, "title": "ok"}]


def test_add_task_trims_and_assigns_ids(tmp_path, monkeypatch):
    use_tmp_tasks(tmp_path, monkeypatch)
    Todo.add_task("  first  ")
    Todo.add_task("second")
    tasks = Todo.load_tasks()
    assert [t["title"] for t in tasks] == ["first", "second"]
    assert [t["id"] for t in tasks] == [1, 2]


def test_blank_title_is_rejected(tmp_path, monkeypatch):
    use_tmp_tasks(tmp_path, monkeypatch)
    Todo.add_task("   ")
    assert Todo.load_tasks() == []


def test_mark_complete_and_delete(tmp_path, monkeypatch):
    use_tmp_tasks(tmp_path, monkeypatch)
    Todo.add_task("one")
    Todo.add_task("two")
    Todo.mark_complete(1)
    assert Todo.load_tasks()[0]["completed"] is True
    Todo.delete_task(1)
    assert [t["title"] for t in Todo.load_tasks()] == ["two"]


def test_unknown_id_is_a_no_op(tmp_path, monkeypatch):
    use_tmp_tasks(tmp_path, monkeypatch)
    Todo.add_task("one")
    Todo.mark_complete(99)
    Todo.delete_task(99)
    assert len(Todo.load_tasks()) == 1
