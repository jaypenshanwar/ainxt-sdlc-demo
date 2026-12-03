import pytest
from datetime import date, datetime, timedelta

from task_tracker import Priority, TaskNotFoundError, TaskService


@pytest.fixture
def svc() -> TaskService:
    return TaskService()


def test_add_task_assigns_incrementing_ids(svc):
    a = svc.add_task("Write report")
    b = svc.add_task("Review PR", Priority.HIGH)
    assert (a.id, b.id) == (1, 2)
    assert b.priority is Priority.HIGH
    assert a.done is False


def test_add_task_rejects_blank_and_long_titles(svc):
    with pytest.raises(ValueError):
        svc.add_task("   ")
    with pytest.raises(ValueError):
        svc.add_task("x" * 201)


def test_complete_task_marks_done(svc):
    t = svc.add_task("Ship release")
    svc.complete_task(t.id)
    assert svc.get_task(t.id).done is True


def test_complete_unknown_task_raises(svc):
    with pytest.raises(TaskNotFoundError):
        svc.complete_task(99)


def test_list_tasks_filters_by_done(svc):
    a = svc.add_task("A")
    svc.add_task("B")
    svc.complete_task(a.id)
    assert [t.title for t in svc.list_tasks(done=True)] == ["A"]
    assert [t.title for t in svc.list_tasks(done=False)] == ["B"]
    assert len(svc.list_tasks()) == 2


def test_add_task_due_date_optional(svc):
    assert svc.add_task("a").due_date is None
    d = date(2026, 1, 5)
    assert svc.add_task("b", due_date=d).due_date == d


@pytest.mark.parametrize("bad", [datetime(2026, 1, 5, 10, 0), "2026-01-05"])
def test_add_task_rejects_non_date_due_date(svc, bad):
    with pytest.raises(TypeError):
        svc.add_task("a", due_date=bad)


def test_set_due_date_updates_and_clears(svc):
    t = svc.add_task("a")
    d = date(2026, 1, 5)
    assert svc.set_due_date(t.id, d).due_date == d
    assert svc.set_due_date(t.id, None).due_date is None


def test_set_due_date_unknown_id_raises(svc):
    with pytest.raises(TaskNotFoundError):
        svc.set_due_date(99, date(2026, 1, 5))


def test_list_overdue_rules(svc):
    today = date(2026, 6, 15)
    due_today = svc.add_task("today", due_date=today)
    yesterday = svc.add_task("yesterday", due_date=today - timedelta(days=1))
    done_overdue = svc.add_task("done", due_date=today - timedelta(days=5))
    svc.complete_task(done_overdue.id)
    svc.add_task("none")
    assert svc.list_overdue(today) == [yesterday]
    assert due_today not in svc.list_overdue(today)
