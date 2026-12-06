"""SQLite persistence for tasks."""
from __future__ import annotations

import builtins
import dataclasses
import sqlite3
from datetime import date

from .models import Priority, Status, Task

SCHEMA = """
CREATE TABLE IF NOT EXISTS tasks (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    title TEXT NOT NULL,
    due TEXT,
    priority INTEGER NOT NULL,
    tags TEXT NOT NULL DEFAULT '',
    status TEXT NOT NULL
);
"""


def _row_to_task(row: sqlite3.Row) -> Task:
    """Convert a database row into a Task (given)."""
    return Task(
        id=row["id"],
        title=row["title"],
        due=date.fromisoformat(row["due"]) if row["due"] else None,
        priority=Priority(row["priority"]),
        tags=row["tags"].split(",") if row["tags"] else [],
        status=Status(row["status"]),
    )


class TaskRepository:
    def __init__(self, path: str = ":memory:") -> None:
        self.conn = sqlite3.connect(path)
        self.conn.row_factory = sqlite3.Row
        self.conn.executescript(SCHEMA)

    def add(self, task: Task) -> Task:
        """Insert and return a copy of the task with its new id."""
        # TODO: INSERT with ? placeholders; tags as ",".join(task.tags); due as isoformat or None
        raise NotImplementedError("TODO: implement this")

    def get(self, task_id: int) -> Task | None:
        # TODO
        raise NotImplementedError("TODO: implement this")

    def list(self, status: Status | None = None, tag: str | None = None) -> builtins.list[Task]:
        """Return tasks ordered by id, optionally filtered by status and/or tag."""
        # TODO
        raise NotImplementedError("TODO: implement this")

    def update(self, task: Task) -> bool:
        # TODO
        raise NotImplementedError("TODO: implement this")

    def delete(self, task_id: int) -> bool:
        # TODO
        raise NotImplementedError("TODO: implement this")
