"""Tests for Day 26. Run: python -m pytest -v"""
import inspect
import shutil
import subprocess
import sys
import typing
from pathlib import Path

import pytest

import typed_events as te

MODULE = Path(te.__file__)


def test_stack():
    s = te.Stack()
    assert s.is_empty() and len(s) == 0 and s.peek() is None
    s.push(1)
    s.push(2)
    assert (len(s), s.peek(), s.pop(), s.pop()) == (2, 2, 2, 1)
    with pytest.raises(IndexError):
        s.pop()


def test_stack_is_generic():
    assert typing.Generic in te.Stack.__mro__ or hasattr(te.Stack, "__type_params__") and te.Stack.__type_params__


def test_first_and_group_by():
    assert te.first([3, 4]) == 3
    assert te.first([]) is None
    assert te.group_by(["apple", "avocado", "kiwi"], lambda w: w[0]) == {"a": ["apple", "avocado"], "k": ["kiwi"]}


def test_notifier_is_a_protocol():
    assert getattr(te.Notifier, "_is_protocol", False), "Notifier should subclass typing.Protocol"
    assert te.Notifier not in te.EmailNotifier.__mro__, "notifiers should NOT inherit from the protocol"


def test_email_notifier():
    n = te.EmailNotifier()
    assert n.channel == "email"
    assert n.send("a@b.com", "hi") is True
    assert n.send("0912345678", "hi") is False
    assert n.outbox == [("a@b.com", "hi")]


def test_sms_notifier():
    n = te.SmsNotifier()
    assert n.send("0912345678", "x" * 200) is True
    assert n.send("091234", "x") is False
    assert n.outbox == [("0912345678", "x" * 160)]


def test_notify_all():
    assert te.notify_all([te.EmailNotifier(), te.SmsNotifier()], "0912345678", "hi") == 1
    assert te.notify_all([], "x", "y") == 0


def test_grade_event_typed_dict():
    hints = typing.get_type_hints(te.GradeEvent)
    assert set(hints) == {"unit", "grade", "score"}
    assert typing.get_args(hints["grade"]) == ("HD", "D", "C", "P", "N")


def test_event_bus():
    bus, seen = te.EventBus(), []
    handler = lambda p: seen.append(p["unit"])  # noqa: E731
    bus.subscribe("grade", handler)
    bus.subscribe("grade", lambda p: seen.append("second"))
    assert bus.publish("grade", {"unit": "COS30082"}) == 2
    assert bus.publish("nobody_listens", {}) == 0
    assert bus.unsubscribe("grade", handler) is True
    assert bus.unsubscribe("grade", handler) is False
    assert bus.publish("grade", {"unit": "X"}) == 1
    assert seen == ["COS30082", "second", "second"]


def test_every_function_is_annotated():
    missing = []
    for _, obj in inspect.getmembers(te):
        candidates = []
        if inspect.isfunction(obj) and obj.__module__ == te.__name__:
            candidates.append(obj)
        elif inspect.isclass(obj) and obj.__module__ == te.__name__:
            candidates += [f for f in vars(obj).values()
                           if inspect.isfunction(f) and f.__module__ == te.__name__
                           and not f.__name__.startswith('_no_init')]
        for func in candidates:
            sig = inspect.signature(func)
            params = [p for name, p in sig.parameters.items() if name not in ("self", "cls")]
            if sig.return_annotation is inspect.Signature.empty or any(
                p.annotation is inspect.Parameter.empty for p in params
            ):
                missing.append(func.__qualname__)
    assert not missing, f"add type hints to: {missing}"


@pytest.mark.skipif(shutil.which("mypy") is None and not __import__("importlib").util.find_spec("mypy"),
                    reason="mypy is not installed (pip install mypy)")
def test_mypy_strict_passes():
    result = subprocess.run([sys.executable, "-m", "mypy", "--strict", str(MODULE)],
                            capture_output=True, text=True)
    assert result.returncode == 0, result.stdout
