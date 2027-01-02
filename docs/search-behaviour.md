# Task search behaviour

`task_search.py` works on plain task dictionaries, matching the JSON storage
format (`title`, plus `completed`; the older `done` key is still accepted).

- `search_tasks(tasks, query)` matches a case-insensitive substring of the
  title only. It does not search priorities or any other field.
- A blank or whitespace-only query returns every task, so an empty search
  box can be treated as "show all" without special-casing it in callers.
- The query is stripped before matching, so surrounding spaces typed by
  accident do not change the result.
- `filter_by_status(tasks, done)` expects a real boolean: `True` for
  completed tasks, `False` for pending ones.
- `pending_first(tasks)` keeps the original order within the pending and
  completed groups; it does not sort by priority or title.

## Edge cases to keep in mind

- A task without a `title` is treated as having an empty title, so it only
  appears for a blank query.
- If both `completed` and `done` are present, `completed` wins.
