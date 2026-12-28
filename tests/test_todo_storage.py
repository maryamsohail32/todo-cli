import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import Todo


def test_load_tasks_returns_empty_for_missing_file(tmp_path, monkeypatch):
    monkeypatch.setattr(Todo, "DATA_FILE", str(tmp_path / "missing.json"))
    assert Todo.load_tasks() == []


def test_load_tasks_returns_empty_for_corrupt_json(tmp_path, monkeypatch):
    data_file = tmp_path / "tasks.json"
    data_file.write_text("{not json", encoding="utf-8")
    monkeypatch.setattr(Todo, "DATA_FILE", str(data_file))
    assert Todo.load_tasks() == []


def test_load_tasks_returns_empty_for_non_list_json(tmp_path, monkeypatch):
    data_file = tmp_path / "tasks.json"
    data_file.write_text(json.dumps({"task": "one"}), encoding="utf-8")
    monkeypatch.setattr(Todo, "DATA_FILE", str(data_file))
    assert Todo.load_tasks() == []


def test_save_and_load_tasks_round_trip(tmp_path, monkeypatch):
    data_file = tmp_path / "tasks.json"
    tasks = [{"task": "Read", "done": False, "priority": "high"}]
    monkeypatch.setattr(Todo, "DATA_FILE", str(data_file))
    Todo.save_tasks(tasks)
    assert Todo.load_tasks() == tasks
