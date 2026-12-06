"""Domain models: Task, Priority, Status."""
from __future__ import annotations

from dataclasses import dataclass, field
from datetime import date
from enum import Enum, IntEnum


class Priority(IntEnum):
    LOW = 1
    MEDIUM = 2
    HIGH = 3

    @classmethod
    def parse(cls, value: Priority | int | str) -> Priority:
        """Accept a Priority, an int 1-3 or a name in any case. Else ValueError."""
        # TODO
        raise NotImplementedError("TODO: implement this")


class Status(str, Enum):
    TODO = "todo"
    DONE = "done"


@dataclass
class Task:
    title: str
    due: date | None = None
    priority: Priority = Priority.MEDIUM
    tags: list[str] = field(default_factory=list)
    status: Status = Status.TODO
    id: int | None = None

    def __post_init__(self) -> None:
        # TODO: validate/normalise title, priority, status and tags (see README)
        pass

    def is_overdue(self, today: date) -> bool:
        # TODO
        raise NotImplementedError("TODO: implement this")
