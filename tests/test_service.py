import pytest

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
