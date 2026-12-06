"""Tests for Day 24. Run: python -m pytest -v"""
import time

import pytest

import decorators as d


@pytest.fixture(autouse=True)
def clean_registry():
    d.REGISTRY.clear()


def test_make_counter():
    c1, c2 = d.make_counter(), d.make_counter()
    assert [c1(), c1(), c1()] == [1, 2, 3]
    assert c2() == 1                           # each counter has its own state


def test_timer():
    @d.timer
    def nap(seconds):
        """Sleep a bit."""
        time.sleep(seconds)
        return "done"

    assert nap(0.05) == "done"
    nap(0)
    assert len(nap.timings) == 2
    assert nap.timings[0] >= 0.04
    assert nap.__name__ == "nap" and nap.__doc__ == "Sleep a bit."


def test_timer_records_even_on_error():
    @d.timer
    def boom():
        raise RuntimeError

    with pytest.raises(RuntimeError):
        boom()
    assert len(boom.timings) == 1


def test_log_calls():
    log = []

    @d.log_calls(log)
    def greet(name, punct="."):
        return f"Hi {name}{punct}"

    greet("An", punct="!")
    greet("Binh")
    assert log == ["greet('An', punct='!') -> 'Hi An!'", "greet('Binh') -> 'Hi Binh.'"]
    assert greet.__name__ == "greet"


def test_retry_succeeds_after_failures():
    calls = []

    @d.retry(times=3, exceptions=(ConnectionError,))
    def flaky():
        calls.append(1)
        if len(calls) < 3:
            raise ConnectionError("network down")
        return "ok"

    assert flaky() == "ok"
    assert len(calls) == 3


def test_retry_gives_up_and_reraises():
    calls = []

    @d.retry(times=2, exceptions=(ConnectionError,))
    def always_fails():
        calls.append(1)
        raise ConnectionError(f"attempt {len(calls)}")

    with pytest.raises(ConnectionError, match="attempt 2"):
        always_fails()
    assert len(calls) == 2


def test_retry_ignores_other_exceptions():
    calls = []

    @d.retry(times=5, exceptions=(ConnectionError,))
    def bug():
        calls.append(1)
        raise KeyError("not retried")

    with pytest.raises(KeyError):
        bug()
    assert len(calls) == 1


def test_memoize():
    calls = []

    @d.memoize
    def square(x):
        calls.append(x)
        return x * x

    assert [square(4), square(4), square(5)] == [16, 16, 25]
    assert calls == [4, 5]
    assert square.cache == {(4,): 16, (5,): 25}


def test_memoize_makes_recursion_fast():
    @d.memoize
    def fib(n):
        return n if n < 2 else fib(n - 1) + fib(n - 2)

    start = time.perf_counter()
    assert fib(100) == 354224848179261915075
    assert time.perf_counter() - start < 0.5


def test_validate_positive():
    @d.validate_positive
    def area(w, h, *, scale=1):
        return w * h * scale

    assert area(2, 3, scale=2) == 12
    with pytest.raises(ValueError):
        area(-2, 3)
    with pytest.raises(ValueError):
        area(2, 3, scale=-1)
    assert area.__name__ == "area"


def test_register():
    @d.register("csv")
    def export_csv(rows):
        return "csv"

    assert d.REGISTRY == {"csv": export_csv}
    assert export_csv([]) == "csv"
    with pytest.raises(ValueError):
        d.register("csv")(lambda rows: None)
