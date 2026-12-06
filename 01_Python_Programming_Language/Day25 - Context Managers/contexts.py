"""Day 25: Context Managers. Fill in every TODO, then run: python -m pytest -v"""
import copy
import os
import tempfile
import time
from contextlib import ExitStack, contextmanager
from pathlib import Path


class Timer:
    """with Timer() as t: ...   then t.elapsed holds the seconds."""

    def __init__(self):
        self.elapsed = None
        self._start = None

    def __enter__(self):
        # TODO
        raise NotImplementedError("TODO: implement this")

    def __exit__(self, exc_type, exc, tb):
        # TODO: set elapsed; return False so errors are not swallowed
        raise NotImplementedError("TODO: implement this")


class Suppress:
    """Swallow the given exception types and remember the caught one in .error."""

    def __init__(self, *exc_types):
        self.exc_types = exc_types
        self.error = None

    def __enter__(self):
        # TODO
        raise NotImplementedError("TODO: implement this")

    def __exit__(self, exc_type, exc, tb):
        # TODO
        raise NotImplementedError("TODO: implement this")


@contextmanager
def working_directory(path):
    """Temporarily change the current working directory."""
    # TODO
    raise NotImplementedError("TODO: implement this")


@contextmanager
def atomic_write(path, encoding="utf-8"):
    """Write to a temp file and replace path only if the block succeeds."""
    # TODO
    raise NotImplementedError("TODO: implement this")


@contextmanager
def temp_env(**variables):
    """Set environment variables inside the block, then restore the old state."""
    # TODO
    raise NotImplementedError("TODO: implement this")


class Transaction:
    """Restore a dict in place if the block raises."""

    def __init__(self, data):
        self.data = data
        self._snapshot = None

    def __enter__(self):
        # TODO
        raise NotImplementedError("TODO: implement this")

    def __exit__(self, exc_type, exc, tb):
        # TODO
        raise NotImplementedError("TODO: implement this")


def read_all(paths):
    """Open every path with an ExitStack and return their contents as a list."""
    # TODO
    raise NotImplementedError("TODO: implement this")


if __name__ == "__main__":
    with Timer() as t:
        sum(range(1_000_000))
    print(f"took {t.elapsed:.4f}s")
    with Suppress(ZeroDivisionError) as s:
        1 / 0
    print("caught:", repr(s.error))
    account = {"balance": 500, "history": []}
    with Suppress(RuntimeError):
        with Transaction(account) as acc:
            acc["balance"] -= 100
            acc["history"].append("withdraw 100")
            raise RuntimeError("payment failed")
    print("after rollback:", account)
