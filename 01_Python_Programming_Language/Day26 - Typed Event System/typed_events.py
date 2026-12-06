"""Day 26: Typed Event System. Add type hints everywhere, fill in every TODO.

Check:  python -m mypy --strict typed_events.py
Test:   python -m pytest -v
"""
from __future__ import annotations

from collections.abc import Callable, Iterable, Sequence
from typing import Generic, Literal, Protocol, TypedDict, TypeVar

T = TypeVar("T")
K = TypeVar("K")


# TODO: make Stack generic in T and add type hints
class Stack:
    def __init__(self):
        self._items = []

    def push(self, item):
        raise NotImplementedError("TODO: implement this")

    def pop(self):
        raise NotImplementedError("TODO: implement this")

    def peek(self):
        raise NotImplementedError("TODO: implement this")

    def is_empty(self):
        raise NotImplementedError("TODO: implement this")

    def __len__(self):
        raise NotImplementedError("TODO: implement this")


# TODO: add type hints
def first(items):
    raise NotImplementedError("TODO: implement this")


def group_by(items, key):
    raise NotImplementedError("TODO: implement this")


# TODO: a Protocol with an attribute `channel: str` and a method `send(to, message) -> bool`
class Notifier:
    pass


# TODO: add type hints and implement send (see README)
class EmailNotifier:
    channel = "email"

    def __init__(self):
        self.outbox = []

    def send(self, to, message):
        raise NotImplementedError("TODO: implement this")


class SmsNotifier:
    channel = "sms"
    MAX_LENGTH = 160

    def __init__(self):
        self.outbox = []

    def send(self, to, message):
        raise NotImplementedError("TODO: implement this")


def notify_all(notifiers, to, message):
    raise NotImplementedError("TODO: implement this")


# TODO: a TypedDict GradeEvent with unit: str, grade: Literal["HD", "D", "C", "P", "N"], score: float
GradeEvent = dict


# TODO: a type alias Handler for "a function taking dict[str, object] and returning None"
Handler = object


# TODO: add type hints and implement EventBus
class EventBus:
    def __init__(self):
        self._handlers = {}

    def subscribe(self, event, handler):
        raise NotImplementedError("TODO: implement this")

    def unsubscribe(self, event, handler):
        raise NotImplementedError("TODO: implement this")

    def publish(self, event, payload):
        raise NotImplementedError("TODO: implement this")


if __name__ == "__main__":
    bus = EventBus()
    bus.subscribe("grade_released", lambda p: print("📣", p["unit"], p["grade"]))
    event: GradeEvent = {"unit": "COS30082", "grade": "HD", "score": 86.5}
    bus.publish("grade_released", dict(event))
    print(notify_all([EmailNotifier(), SmsNotifier()], "0912345678", "Your HD is out!"))
