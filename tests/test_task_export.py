from task_export import to_csv, to_markdown

TASKS = [
    {"title": "Buy milk, eggs", "completed": False},
    {"title": "Ship release", "completed": True},
]


def test_markdown_checklist_marks_completed_tasks():
    assert to_markdown(TASKS) == "# Tasks\n\n- [ ] Buy milk, eggs\n- [x] Ship release\n"


def test_csv_quotes_titles_containing_commas():
    output = to_csv(TASKS)
    assert output.splitlines()[0] == "title,completed"
    assert '"Buy milk, eggs",false' in output
    assert "Ship release,true" in output


def test_empty_export_still_has_headers():
    assert to_markdown([]) == "# Tasks\n\n"
    assert to_csv([]).strip() == "title,completed"
