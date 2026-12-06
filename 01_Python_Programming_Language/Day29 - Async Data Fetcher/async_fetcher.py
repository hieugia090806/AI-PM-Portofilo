"""Day 29: Async Data Fetcher. Fill in every TODO, then run: python -m pytest -v"""
import asyncio
import time


async def fetch(url, delay=0.1):
    """Simulated HTTP GET (given). URLs containing 'fail' raise ConnectionError."""
    await asyncio.sleep(delay)
    if "fail" in url:
        raise ConnectionError(url)
    return f"ok:{url}"


async def fetch_all(urls, delay=0.1):
    # TODO
    raise NotImplementedError("TODO: implement this")


async def fetch_all_safe(urls, delay=0.1):
    # TODO: gather(..., return_exceptions=True), then turn exceptions into strings
    raise NotImplementedError("TODO: implement this")


async def fetch_with_timeout(url, delay, timeout):
    # TODO: asyncio.wait_for; return None on TimeoutError
    raise NotImplementedError("TODO: implement this")


async def fetch_limited(urls, limit, delay=0.05):
    """Return (results, peak concurrency) with at most `limit` fetches at once."""
    semaphore = asyncio.Semaphore(limit)
    running = 0
    peak = 0
    # TODO: write an inner coroutine guarded by `async with semaphore:` that tracks running/peak
    raise NotImplementedError("TODO: implement this")


async def retry(coro_factory, attempts=3, delay=0):
    """Await coro_factory() until it succeeds, at most `attempts` times."""
    # TODO
    raise NotImplementedError("TODO: implement this")


async def pipeline(urls, n_workers=3, delay=0.05):
    """Fetch URLs with n_workers consumers from an asyncio.Queue. Return sorted successes."""
    q = asyncio.Queue()
    results = []
    # TODO
    raise NotImplementedError("TODO: implement this")
    return sorted(results)


async def main():
    urls = [f"/item/{i}" for i in range(10)]
    start = time.perf_counter()
    await fetch_all(urls)
    print(f"Fetched 10 endpoints in {time.perf_counter() - start:.2f} s (sequential would take 2.00 s)")
    print("Results with failures:", await fetch_all_safe(["/a", "/fail", "/c"]))
    _, peak = await fetch_limited(urls, limit=3)
    print("Peak concurrency with limit=3:", peak)


if __name__ == "__main__":
    asyncio.run(main())
