import logging
from datetime import date

import pytest

from taskman.models import Priority, Status


def test_add(service):
    task = service.add("Assignment", due=date(2026, 12, 12), priority="high", tags=["Uni"])
    assert task.id == 1
    assert task.priority is Priority.HIGH and task.tags == ["uni"]


def test_add_rejects_past_due(service):
    with pytest.raises(ValueError):
        service.add("Too late", due=date(2026, 12, 5))


def test_add_logs(service, caplog):
    with caplog.at_level(logging.INFO, logger="taskman"):
        service.add("Logged")
    assert "Added task #1" in caplog.text


def test_complete_and_reopen(service):
    task = service.add("x")
    assert service.complete(task.id).status is Status.DONE
    assert service.repo.get(task.id).status is Status.DONE
    assert service.reopen(task.id).status is Status.TODO
    with pytest.raises(KeyError):
        service.complete(99)


def test_overdue(service, repo):
    from taskman.models import Task
    repo.add(Task("old 2", due=date(2026, 12, 3)))
    repo.add(Task("old 1", due=date(2026, 11, 30)))
    repo.add(Task("old done", due=date(2026, 11, 1), status="done"))
    service.add("future", due=date(2026, 12, 20))
    assert [t.title for t in service.overdue()] == ["old 1", "old 2"]


def test_agenda(service):
    service.add("low later", due=date(2026, 12, 10), priority="low")
    service.add("high later", due=date(2026, 12, 10), priority="high")
    service.add("today", due=date(2026, 12, 6))
    service.add("edge", due=date(2026, 12, 13))
    service.add("too far", due=date(2026, 12, 14))
    service.add("no due")
    done = service.add("done soon", due=date(2026, 12, 7))
    service.complete(done.id)
    assert [t.title for t in service.agenda(7)] == ["today", "high later", "low later", "edge"]
    assert [t.title for t in service.agenda(0)] == ["today"]


def test_stats(service, repo):
    assert service.stats() == {"total": 0, "done": 0, "todo": 0, "overdue": 0, "completion_rate": 0.0}
    from taskman.models import Task
    repo.add(Task("late", due=date(2026, 12, 1)))
    a = service.add("a")
    service.add("b")
    service.complete(a.id)
    assert service.stats() == {"total": 3, "done": 1, "todo": 2, "overdue": 1, "completion_rate": 33.3}
