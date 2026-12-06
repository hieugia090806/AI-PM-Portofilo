"""Tests for Day 23. Run: python -m pytest -v"""
import inspect
from itertools import count

import pytest

from pipeline import (
    Countdown,
    batched,
    fibonacci,
    flatten_deep,
    grep,
    read_lines,
    running_average,
    sliding_window,
    take,
    unique,
)


class Spy:
    """An infinite iterable that remembers how many items were pulled."""

    def __init__(self):
        self.pulled = 0

    def __iter__(self):
        for i in count():
            self.pulled += 1
            yield i


def test_countdown_is_an_iterator():
    c = Countdown(3)
    assert iter(c) is c
    assert next(c) == 3
    assert list(c) == [2, 1]
    assert list(c) == []                  # exhausted
    assert list(Countdown(0)) == []


def test_fibonacci_is_infinite_generator():
    assert inspect.isgeneratorfunction(fibonacci)
    assert take(fibonacci(), 10) == [0, 1, 1, 2, 3, 5, 8, 13, 21, 34]


def test_take():
    assert take(range(100), 3) == [0, 1, 2]
    assert take([1, 2], 5) == [1, 2]


def test_read_lines_is_lazy(tmp_path):
    path = tmp_path / "f.txt"
    path.write_text("  a  \n\n b\n   \nc", encoding="utf-8")
    gen = read_lines(path)
    assert inspect.isgenerator(gen)
    assert list(gen) == ["a", "b", "c"]


def test_grep_pipeline_stops_early():
    spy = Spy()
    lines = (f"line {i} ERROR" if i % 10 == 0 else f"line {i} ok" for i in spy)
    assert take(grep("ERROR", lines), 3) == ["line 0 ERROR", "line 10 ERROR", "line 20 ERROR"]
    assert spy.pulled == 21               # nothing after the third match was read


def test_batched():
    assert list(batched(range(7), 3)) == [(0, 1, 2), (3, 4, 5), (6,)]
    assert list(batched([], 2)) == []
    assert take(batched(Spy(), 2), 2) == [(0, 1), (2, 3)]   # works on infinite input
    with pytest.raises(ValueError):
        list(batched([1], 0))


def test_sliding_window():
    assert list(sliding_window("abcde", 3)) == [("a", "b", "c"), ("b", "c", "d"), ("c", "d", "e")]
    assert list(sliding_window([1, 2], 3)) == []


def test_running_average():
    assert list(running_average([10, 20, 30, 40])) == [10, 15, 20, 25]
    assert take(running_average(Spy()), 3) == [0, 0.5, 1.0]


def test_flatten_deep():
    assert list(flatten_deep([1, [2, [3, [4]], 5], [], [[6]]])) == [1, 2, 3, 4, 5, 6]


def test_unique():
    assert list(unique("abracadabra")) == ["a", "b", "r", "c", "d"]
    assert take(unique(x % 3 for x in Spy()), 3) == [0, 1, 2]
