from datetime import date

import pytest

from taskman.models import Priority, Status, Task


@pytest.mark.parametrize(
    "value, expected",
    [(Priority.HIGH, Priority.HIGH), (1, Priority.LOW), ("high", Priority.HIGH), (" Medium ", Priority.MEDIUM)],
)
def test_priority_parse(value, expected):
    assert Priority.parse(value) is expected


@pytest.mark.parametrize("bad", ["urgent", 0, 4, None, 2.5])
def test_priority_parse_invalid(bad):
    with pytest.raises(ValueError):
        Priority.parse(bad)


def test_task_defaults():
    t = Task("  Read chapter 3 ")
    assert (t.title, t.due, t.priority, t.tags, t.status, t.id) == (
        "Read chapter 3", None, Priority.MEDIUM, [], Status.TODO, None)


def test_task_normalises():
    t = Task("x", priority="high", status="done", tags=["Uni", " ml ", "uni", ""])
    assert t.priority is Priority.HIGH
    assert t.status is Status.DONE
    assert t.tags == ["ml", "uni"]


def test_task_empty_title():
    with pytest.raises(ValueError):
        Task("   ")


def test_is_overdue():
    today = date(2026, 12, 6)
    assert Task("a", due=date(2026, 12, 5)).is_overdue(today) is True
    assert Task("b", due=today).is_overdue(today) is False
    assert Task("c").is_overdue(today) is False
    assert Task("d", due=date(2026, 12, 1), status=Status.DONE).is_overdue(today) is False
