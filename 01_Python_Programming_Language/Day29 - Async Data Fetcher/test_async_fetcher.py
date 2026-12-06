"""Tests for Day 29. Run: python -m pytest -v"""
import asyncio
import inspect
import time

import pytest

import async_fetcher as af

URLS = [f"/item/{i}" for i in range(10)]


def run(coro):
    return asyncio.run(coro)


def test_functions_are_coroutines():
    for name in ["fetch_all", "fetch_all_safe", "fetch_with_timeout", "fetch_limited", "retry", "pipeline"]:
        assert inspect.iscoroutinefunction(getattr(af, name)), f"{name} must be 'async def'"


def test_fetch_all_concurrent_and_ordered():
    start = time.perf_counter()
    results = run(af.fetch_all(URLS, delay=0.2))
    assert results == [f"ok:{u}" for u in URLS]
    assert time.perf_counter() - start < 0.6         # concurrent, not 2 seconds


def test_fetch_all_raises_on_failure():
    with pytest.raises(ConnectionError):
        run(af.fetch_all(["/a", "/fail"]))


def test_fetch_all_safe():
    assert run(af.fetch_all_safe(["/a", "/fail", "/c"], delay=0.01)) == [
        "ok:/a", "ERROR ConnectionError: /fail", "ok:/c"]


def test_fetch_with_timeout():
    assert run(af.fetch_with_timeout("/fast", delay=0.01, timeout=0.5)) == "ok:/fast"
    start = time.perf_counter()
    assert run(af.fetch_with_timeout("/slow", delay=2, timeout=0.1)) is None
    assert time.perf_counter() - start < 1


@pytest.mark.parametrize("limit", [1, 3, 5])
def test_fetch_limited(limit):
    results, peak = run(af.fetch_limited(URLS, limit=limit, delay=0.02))
    assert results == [f"ok:{u}" for u in URLS]
    assert peak == limit


def test_retry_eventually_succeeds():
    calls = []

    async def flaky():
        calls.append(1)
        if len(calls) < 3:
            raise ConnectionError("try again")
        return "done"

    assert run(af.retry(flaky, attempts=3)) == "done"
    assert len(calls) == 3


def test_retry_gives_up():
    calls = []

    async def broken():
        calls.append(1)
        raise ConnectionError(f"attempt {len(calls)}")

    with pytest.raises(ConnectionError, match="attempt 2"):
        run(af.retry(broken, attempts=2))


def test_pipeline():
    urls = ["/b", "/fail-1", "/a", "/c", "/fail-2", "/d"]
    start = time.perf_counter()
    assert run(af.pipeline(urls, n_workers=3, delay=0.1)) == ["ok:/a", "ok:/b", "ok:/c", "ok:/d"]
    assert time.perf_counter() - start < 0.5          # 6 urls / 3 workers ≈ 0.2 s
