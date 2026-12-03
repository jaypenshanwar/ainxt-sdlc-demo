"""In-memory task service used to demo the AiNxt SDLC pipeline."""

from datetime import date, datetime
from typing import Optional

from .models import Priority, Task


class TaskNotFoundError(KeyError):
    """Raised when a task id does not exist."""


class TaskService:
    def __init__(self) -> None:
        self._tasks: dict[int, Task] = {}
        self._next_id = 1

    @staticmethod
    def _validate_due_date(value: Optional[date]) -> None:
        if value is not None and (not isinstance(value, date) or isinstance(value, datetime)):
            raise TypeError("due_date must be a date (not datetime) or None")

    def add_task(
        self,
        title: str,
        priority: Priority = Priority.MEDIUM,
        due_date: Optional[date] = None,
    ) -> Task:
        title = (title or "").strip()
        if not title:
            raise ValueError("title must not be empty")
        if len(title) > 200:
            raise ValueError("title must be at most 200 characters")
        self._validate_due_date(due_date)
        task = Task(
            id=self._next_id, title=title, priority=Priority(priority), due_date=due_date
        )
        self._tasks[task.id] = task
        self._next_id += 1
        return task

    def get_task(self, task_id: int) -> Task:
        try:
            return self._tasks[task_id]
        except KeyError:
            raise TaskNotFoundError(task_id) from None

    def set_due_date(self, task_id: int, due_date: Optional[date]) -> Task:
        task = self.get_task(task_id)
        self._validate_due_date(due_date)
        task.due_date = due_date
        return task

    def list_overdue(self, today: date) -> list[Task]:
        return [
            t
            for t in self.list_tasks()
            if t.due_date is not None and t.due_date < today and not t.done
        ]

    def complete_task(self, task_id: int) -> Task:
        task = self.get_task(task_id)
        task.done = True
        return task

    def list_tasks(self, done: Optional[bool] = None) -> list[Task]:
        tasks = sorted(self._tasks.values(), key=lambda t: t.id)
        if done is None:
            return tasks
        return [t for t in tasks if t.done is done]
