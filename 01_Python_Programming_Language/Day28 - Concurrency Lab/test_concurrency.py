"""Tests for Day 28. Run: python -m pytest -v"""
import threading

from concurrency import (
    SafeCounter,
    count_primes,
    count_primes_parallel,
    download_sequential,
    download_threaded,
    hammer,
    process_with_workers,
    timed,
)

URLS = [f"u{i}" for i in range(10)]


def test_download_sequential():
    pages, seconds = timed(download_sequential, URLS[:3], 0.05)
    assert pages == ["<html>u0</html>", "<html>u1</html>", "<html>u2</html>"]
    assert seconds >= 0.15


def test_download_threaded_same_result_and_faster():
    pages, seconds = timed(download_threaded, URLS, 0.2)
    assert pages == [f"<html>{u}</html>" for u in URLS]       # order preserved
    assert seconds < 1.0                                       # sequential would take 2 s


def test_count_primes():
    assert count_primes(10) == 4
    assert count_primes(2) == 0
    assert count_primes(1000) == 168


def test_count_primes_parallel():
    assert count_primes_parallel([10, 100, 1000], workers=2) == [4, 25, 168]


def test_safe_counter_with_threads():
    assert hammer(SafeCounter(), threads=8, times=5_000) == 40_000


def test_safe_counter_has_a_lock():
    lock_type = type(threading.Lock())
    assert any(isinstance(v, lock_type) for v in vars(SafeCounter()).values())


def test_process_with_workers():
    seen_threads = set()

    def square(x):
        seen_threads.add(threading.get_ident())
        return x * x

    assert process_with_workers(range(20), square, n_workers=4) == sorted(x * x for x in range(20))
    assert threading.get_ident() not in seen_threads          # work happened in worker threads
    assert process_with_workers([], square) == []


def test_timed():
    result, seconds = timed(sum, [1, 2, 3])
    assert result == 6
    assert seconds >= 0
