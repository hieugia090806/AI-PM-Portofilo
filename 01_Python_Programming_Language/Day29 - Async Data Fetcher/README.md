# Day 29: Async Data Fetcher ⚡

> **Phase 3: Advanced** · Level: Advanced · Time: about 2 hours

## What you will build

The same "download many things" problem as Day 28, solved with `asyncio`: one thread, thousands of concurrent waits. You will fetch many (simulated) API endpoints at once, survive failures, enforce timeouts, limit concurrency so you do not overload a server, retry flaky calls, and run a producer/consumer pipeline.

```
Fetched 10 endpoints in 0.21 s (sequential would take 2.00 s)
Results with failures: ['ok:/a', 'ERROR ConnectionError: /fail', 'ok:/c']
Peak concurrency with limit=3: 3
```

## Concepts you will learn

| Concept | Quick example |
|---------|---------------|
| `async def` and `await` | A coroutine pauses at `await` and lets others run |
| `asyncio.run(main())` | The entry point that starts the event loop |
| `asyncio.sleep` vs `time.sleep` | `time.sleep` blocks **everything**; never use it in async code |
| `asyncio.gather(*coros)` | Run many coroutines concurrently, results in order |
| `return_exceptions=True` | Get exceptions back as values instead of failing all |
| `asyncio.wait_for(coro, timeout)` | Raises `TimeoutError` when too slow |
| `asyncio.Semaphore(n)` | At most `n` coroutines inside `async with sem:` |
| `asyncio.Queue` | Async producer/consumer |
| `asyncio.create_task` | Start a coroutine in the background |

## Your tasks (in `async_fetcher.py`)

1. `fetch(url, delay=0.1)`: given. Simulates a request; a URL containing `"fail"` raises `ConnectionError(url)`.
2. `fetch_all(urls, delay=0.1)`: fetch concurrently with `gather`; results in input order.
3. `fetch_all_safe(urls, delay=0.1)`: like `fetch_all`, but failures become strings `f"ERROR {type(e).__name__}: {e}"` instead of crashing.
4. `fetch_with_timeout(url, delay, timeout)`: return the result, or `None` if it takes longer than `timeout`.
5. `fetch_limited(urls, limit, delay=0.05)`: never more than `limit` fetches at the same time (use a `Semaphore`). Return `(results, peak)` where `peak` is the highest number of fetches running at once.
6. `retry(coro_factory, attempts=3, delay=0)`: call `await coro_factory()` until it succeeds; after `attempts` failures re-raise the last error. (A factory is needed because a coroutine object can only be awaited once.)
7. `pipeline(urls, n_workers=3, delay=0.05)`: put the URLs in an `asyncio.Queue`; `n_workers` consumer tasks fetch them; return the sorted results of successful fetches only.

## How to check your work

```bash
cd "Day29 - Async Data Fetcher"
python -m pytest -v
python async_fetcher.py
```

The tests call your coroutines with `asyncio.run(...)`, so no extra pytest plugin is needed.

<details>
<summary>💡 Hints</summary>

* `await asyncio.gather(*(fetch(u, delay) for u in urls))`
* Peak concurrency: keep a counter `running`; increase it after entering the semaphore, decrease it in `finally`, and update `peak = max(peak, running)`. Since asyncio runs on one thread, plain variables are safe here (unlike Day 28!).
* Queue workers: `while True: url = await q.get()`, wrap the work in `try / finally: q.task_done()`; after `await q.join()`, cancel the workers.

</details>

## Stretch goals ⭐

1. Replace the fake `fetch` with real HTTP calls using `httpx.AsyncClient` (`pip install httpx`) against a public API such as `https://api.github.com/users/<name>`.
2. Add exponential backoff with jitter to `retry`.
3. Use `asyncio.TaskGroup` (Python 3.11+) instead of `gather` and compare error handling.

## Self-check questions

* Why does one `time.sleep(1)` inside a coroutine freeze all the others?
* When would you choose asyncio over threads, and when threads over asyncio?
* What happens to the other tasks in `gather` when one raises and `return_exceptions` is `False`?
