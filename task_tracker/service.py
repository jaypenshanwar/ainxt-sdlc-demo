"""In-memory task service used to demo the AiNxt SDLC pipeline."""

from datetime import date, datetime, timezone
from typing import Optional

from .models import Priority, Task


class TaskNotFoundError(KeyError):
    """Raised when a task id does not exist."""


class TaskService:
    def __init__(self) -> None:
        self._tasks: dict[int, Task] = {}
        self._next_id = 1

    def add_task(self, title: str, priority: Priority = Priority.MEDIUM,
                 due_date: Optional[date] = None) -> Task:
        title = (title or "").strip()
        if not title:
            raise ValueError("title must not be empty")
        if len(title) > 200:
            raise ValueError("title must be at most 200 characters")
        if due_date is not None and (
            isinstance(due_date, datetime) or not isinstance(due_date, date)
        ):
            raise ValueError("due_date must be a date")
        task = Task(
            id=self._next_id,
            title=title,
            priority=Priority(priority),
            due_date=due_date,
        )
        self._tasks[task.id] = task
        self._next_id += 1
        return task

    def get_task(self, task_id: int) -> Task:
        try:
            return self._tasks[task_id]
        except KeyError:
            raise TaskNotFoundError(task_id) from None

    def complete_task(self, task_id: int) -> Task:
        task = self.get_task(task_id)
        task.done = True
        return task

    def list_tasks(self, done: Optional[bool] = None) -> list[Task]:
        tasks = sorted(self._tasks.values(), key=lambda t: t.id)
        if done is None:
            return tasks
        return [t for t in tasks if t.done is done]

    def list_overdue_tasks(self, today: Optional[date] = None) -> list[Task]:
        if today is None:
            today = datetime.now(timezone.utc).date()
        return [
            t for t in self.list_tasks(done=False)
            if t.due_date is not None and t.due_date < today
        ]
