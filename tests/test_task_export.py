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


def test_export_defaults_for_missing_fields_and_ignores_extras():
    tasks = [
        {"title": 'Say "hi"', "priority": "high"},
        {"completed": True},
    ]
    assert to_markdown(tasks) == '# Tasks\n\n- [ ] Say "hi"\n- [x] \n'
    output = to_csv(tasks)
    assert '"Say ""hi""",false' in output
    assert ",true" in output
