"""Day 24: Decorator Toolkit. Fill in every TODO, then run: python -m pytest -v"""
import functools
import time

REGISTRY = {}


def make_counter():
    """Return a function that returns 1, 2, 3, ... on each call."""
    # TODO: closure + nonlocal
    raise NotImplementedError("TODO: implement this")


def timer(func):
    """Record the duration of each call (seconds) in wrapper.timings."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def log_calls(log):
    """Decorator factory: append "name(args) -> result" to log for each call."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def retry(times=3, exceptions=(Exception,)):
    """Decorator factory: retry up to `times` attempts on the given exceptions."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def memoize(func):
    """Cache results by positional arguments in wrapper.cache."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def validate_positive(func):
    """Raise ValueError if any int/float argument is negative."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def register(name):
    """Decorator factory: store the function in REGISTRY[name], return it unchanged."""
    # TODO
    raise NotImplementedError("TODO: implement this")


if __name__ == "__main__":
    log = []

    @log_calls(log)
    @timer
    def slow_add(a, b):
        """Add two numbers slowly."""
        time.sleep(0.1)
        return a + b

    slow_add(2, 3)
    print(log, slow_add.__name__, slow_add.__doc__)

    @memoize
    def fib(n):
        return n if n < 2 else fib(n - 1) + fib(n - 2)

    print(fib(80), len(fib.cache), "cached values")
