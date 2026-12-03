# task-tracker (AiNxt SDLC demo)

A tiny in-memory task tracker used only to test the AiNxt Enterprise SDLC
pipeline. It uses only the standard library; `pytest` is needed for the tests.

```bash
python -m venv .venv && . .venv/bin/activate
pip install -r requirements.txt
python -m pytest -q
```

Layout:

- `task_tracker/models.py`: the `Task` dataclass and the `Priority` enum
- `task_tracker/service.py`: `TaskService` (add, get, complete, list, list overdue)
- `tests/`: pytest suite

Tasks may have an optional `due_date` (a `date`). `list_overdue_tasks(today=None)` returns open tasks due strictly before today (UTC); done tasks and tasks due today are not overdue.
