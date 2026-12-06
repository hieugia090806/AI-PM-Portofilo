"""Command line interface: python -m taskman ... or the `taskman` command after pip install -e ."""
from __future__ import annotations

import argparse
import logging
import sys
from collections.abc import Sequence
from datetime import date

from .models import Status, Task
from .service import TaskService
from .storage import TaskRepository


def format_task(task: Task) -> str:
    """One line per task (given)."""
    due = task.due.isoformat() if task.due else "-" * 10
    mark = "✔" if task.status is Status.DONE else " "
    tags = f"  [{', '.join(task.tags)}]" if task.tags else ""
    return f"#{task.id:<3}{due}  {task.priority.name:<7}{mark} {task.title}{tags}"


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="taskman", description="Student task manager")
    # TODO: --db (default tasks.db), -v/--verbose, and sub-commands add, list, done, agenda, stats
    pass
    return parser


def main(argv: Sequence[str] | None = None, service: TaskService | None = None) -> int:
    args = build_parser().parse_args(argv)
    # TODO 1: logging.basicConfig(level=DEBUG if args.verbose else WARNING)
    # TODO 2: service = service or TaskService(TaskRepository(args.db))
    # TODO 3: dispatch commands, print results, handle ValueError / KeyError -> stderr, return 1
    raise NotImplementedError("TODO: implement this")


if __name__ == "__main__":
    sys.exit(main())
