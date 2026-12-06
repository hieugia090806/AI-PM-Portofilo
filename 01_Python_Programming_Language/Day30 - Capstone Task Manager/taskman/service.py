"""Business rules for tasks. 'today' is injected so tests can freeze time."""
from __future__ import annotations

import dataclasses
import logging
from collections.abc import Callable, Iterable
from datetime import date, timedelta

from .models import Priority, Status, Task
from .storage import TaskRepository

logger = logging.getLogger(__name__)


class TaskService:
    def __init__(self, repo: TaskRepository, today: Callable[[], date] = date.today) -> None:
        self.repo = repo
        self.today = today

    def add(self, title: str, due: date | None = None, priority: Priority | int | str = "medium",
            tags: Iterable[str] = ()) -> Task:
        # TODO: due in the past -> ValueError; save; log at INFO; return the saved task
        raise NotImplementedError("TODO: implement this")

    def complete(self, task_id: int) -> Task:
        # TODO
        raise NotImplementedError("TODO: implement this")

    def reopen(self, task_id: int) -> Task:
        # TODO
        raise NotImplementedError("TODO: implement this")

    pass

    def overdue(self) -> list[Task]:
        # TODO
        raise NotImplementedError("TODO: implement this")

    def agenda(self, days: int = 7) -> list[Task]:
        # TODO
        raise NotImplementedError("TODO: implement this")

    def stats(self) -> dict[str, float]:
        # TODO
        raise NotImplementedError("TODO: implement this")
