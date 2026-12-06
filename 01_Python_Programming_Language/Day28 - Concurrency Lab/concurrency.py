"""Day 28: Concurrency Lab. Fill in every TODO, then run: python -m pytest -v"""
import queue
import threading
import time
from concurrent.futures import ProcessPoolExecutor, ThreadPoolExecutor


def fake_download(url, delay=0.2):
    """Pretend to download a page (given)."""
    time.sleep(delay)
    return f"<html>{url}</html>"


def download_sequential(urls, delay=0.2):
    # TODO
    raise NotImplementedError("TODO: implement this")


def download_threaded(urls, delay=0.2, max_workers=10):
    # TODO: ThreadPoolExecutor + map (keeps order)
    raise NotImplementedError("TODO: implement this")


def count_primes(limit):
    """Return how many primes are < limit (CPU heavy on purpose)."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def count_primes_parallel(limits, workers=4):
    # TODO: ProcessPoolExecutor + map
    raise NotImplementedError("TODO: implement this")


class SafeCounter:
    def __init__(self):
        self.value = 0
        # TODO: create a threading.Lock
        pass

    def increment(self):
        # TODO: protect the update with the lock
        raise NotImplementedError("TODO: implement this")


class UnsafeCounter:
    """For comparison only (given)."""

    def __init__(self):
        self.value = 0

    def increment(self):
        current = self.value
        time.sleep(0)            # invite a thread switch right here
        self.value = current + 1


def hammer(counter, threads=8, times=10_000):
    """Call counter.increment() `times` times from each of `threads` threads. Return counter.value."""
    # TODO: create threading.Thread objects, start them all, then join them all
    raise NotImplementedError("TODO: implement this")


def process_with_workers(items, worker_func, n_workers=4):
    """Producer/consumer with queue.Queue. Return sorted results."""
    tasks = queue.Queue()
    results = []
    results_lock = threading.Lock()
    # TODO: put items + one None per worker; workers loop until they get None
    pass
    return sorted(results)


def timed(func, *args, **kwargs):
    """Return (result, elapsed seconds)."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def main():
    urls = [f"https://example.com/page{i}" for i in range(10)]
    _, t1 = timed(download_sequential, urls)
    _, t2 = timed(download_threaded, urls)
    print(f"Sequential download of 10 pages : {t1:.2f} s")
    print(f"Threaded download of 10 pages   : {t2:.2f} s   (≈ {t1 / t2:.0f}x faster)")
    limits = [150_000] * 4
    _, t3 = timed(lambda: [count_primes(n) for n in limits])
    _, t4 = timed(count_primes_parallel, limits, 4)
    print(f"Count primes, 1 process         : {t3:.2f} s")
    print(f"Count primes, 4 processes       : {t4:.2f} s")
    print(f"Unsafe counter (no lock)        : {hammer(UnsafeCounter(), 8, 50_000):_}")
    print(f"Safe counter (with lock)        : {hammer(SafeCounter(), 8, 50_000):_}")


if __name__ == "__main__":   # required on Windows for ProcessPoolExecutor
    main()
