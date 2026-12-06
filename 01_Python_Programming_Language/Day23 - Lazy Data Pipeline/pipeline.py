"""Day 23: Lazy Data Pipeline (iterators and generators). Fill in every TODO, then run: python -m pytest -v"""
from collections import deque
from itertools import islice


class Countdown:
    """Iterator yielding start, start-1, ..., 1."""

    def __init__(self, start):
        self.current = start

    def __iter__(self):
        # TODO: an iterator returns itself
        raise NotImplementedError("TODO: implement this")

    def __next__(self):
        # TODO
        raise NotImplementedError("TODO: implement this")


def fibonacci():
    """Infinite generator of Fibonacci numbers: 0, 1, 1, 2, 3, 5, ..."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def take(iterable, n):
    """Return the first n items as a list (use islice)."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def read_lines(path):
    """Yield stripped, non blank lines of a text file."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def grep(pattern, lines):
    """Yield lines that contain pattern."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def batched(iterable, n):
    """Yield tuples of n items; the last may be shorter. n < 1 -> ValueError."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def sliding_window(iterable, n):
    """Yield tuples of n consecutive items."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def running_average(numbers):
    """Yield the average of all numbers seen so far."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def flatten_deep(nested):
    """Yield all non list items from nested lists of any depth."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def unique(iterable):
    """Yield items the first time they appear, keeping order."""
    # TODO
    raise NotImplementedError("TODO: implement this")


if __name__ == "__main__":
    print(list(Countdown(5)))
    print(take(fibonacci(), 10))
    print(list(batched(range(7), 3)))
    print(list(sliding_window("abcde", 3)))
    print([round(x, 2) for x in running_average([10, 20, 30, 40])])
    print(list(flatten_deep([1, [2, [3, [4]], 5]])))
    print(take(unique(x % 7 for x in fibonacci()), 7))
