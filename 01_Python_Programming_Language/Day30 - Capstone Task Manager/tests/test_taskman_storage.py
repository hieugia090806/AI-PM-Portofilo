from datetime import date

from taskman.models import Priority, Status, Task


def test_add_returns_copy_with_id(repo):
    original = Task("Write report", due=date(2026, 12, 18), priority="high", tags=["uni"])
    saved = repo.add(original)
    assert saved.id == 1 and original.id is None
    assert repo.add(Task("Second")).id == 2


def test_get_round_trip(repo):
    saved = repo.add(Task("Write report", due=date(2026, 12, 18), priority="high", tags=["uni", "cos40005"]))
    assert repo.get(saved.id) == saved
    assert repo.get(999) is None


def test_task_without_due_or_tags(repo):
    saved = repo.add(Task("Gym"))
    loaded = repo.get(saved.id)
    assert loaded.due is None and loaded.tags == []


def test_list_filters(repo):
    repo.add(Task("a", tags=["uni"]))
    repo.add(Task("b", tags=["uni-club"], status=Status.DONE))
    repo.add(Task("c", tags=["health", "uni"], status=Status.DONE))
    assert [t.title for t in repo.list()] == ["a", "b", "c"]
    assert [t.title for t in repo.list(status=Status.DONE)] == ["b", "c"]
    assert [t.title for t in repo.list(tag="UNI")] == ["a", "c"]          # whole tags only
    assert [t.title for t in repo.list(status=Status.DONE, tag="uni")] == ["c"]


def test_update_and_delete(repo):
    saved = repo.add(Task("a"))
    saved.priority = Priority.LOW
    saved.status = Status.DONE
    assert repo.update(saved) is True
    assert repo.get(saved.id).status is Status.DONE
    assert repo.update(Task("ghost", id=42)) is False
    assert repo.delete(saved.id) is True
    assert repo.delete(saved.id) is False
