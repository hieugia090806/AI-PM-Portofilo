# Day 28: Concurrency Lab 🧵

> **Phase 3: Advanced** · Level: Advanced · Time: about 2 hours

## What you will build

A set of experiments that show **when** concurrency speeds things up and **which tool** to use: threads for waiting (I/O bound work like downloads), processes for computing (CPU bound work like counting primes), locks to avoid race conditions, and a queue for producer/consumer pipelines.

```
Sequential download of 10 pages : 2.01 s
Threaded download of 10 pages   : 0.21 s   (≈ 10x faster)
Count primes, 1 process         : 3.10 s
Count primes, 4 processes       : 0.95 s
Unsafe counter (no lock)        : 3_517_204   ← wrong, should be 4_000_000
Safe counter (with lock)        : 4_000_000
```

*(Your numbers will differ; the unsafe counter may even come out right on some machines. Try more threads.)*

## Concepts you will learn

| Concept | Quick example |
|---------|---------------|
| I/O bound vs CPU bound | Waiting for a network vs crunching numbers |
| The GIL | Only one thread runs Python bytecode at a time; threads still help while **waiting** |
| `concurrent.futures.ThreadPoolExecutor` | `pool.map(func, items)` keeps the input order |
| `ProcessPoolExecutor` | Real parallelism on several CPU cores |
| `if __name__ == "__main__":` | **Required** on Windows when using processes |
| Race conditions | `counter += 1` is not atomic across threads |
| `threading.Lock` | `with self._lock: self.value += 1` |
| `queue.Queue` | Thread safe hand-off between producers and consumers |
| `time.perf_counter()` | Precise timing for benchmarks |

## Your tasks (in `concurrency.py`)

1. `fake_download(url, delay=0.2)`: given. Sleeps to simulate network time and returns `f"<html>{url}</html>"`.
2. `download_sequential(urls, delay=0.2)`: download one by one, return the pages in order.
3. `download_threaded(urls, delay=0.2, max_workers=10)`: same result using a `ThreadPoolExecutor`.
4. `count_primes(limit)`: how many primes are below `limit` (a deliberately slow, CPU heavy loop is fine).
5. `count_primes_parallel(limits, workers=4)`: run `count_primes` for every limit in a `ProcessPoolExecutor`, return the results in order.
6. `SafeCounter`: `increment()` protected by a `threading.Lock`, `value` attribute.
7. `hammer(counter, threads=8, times=10_000)`: start `threads` threads that each call `counter.increment()` `times` times; wait for all (`join`) and return `counter.value`.
8. `process_with_workers(items, worker_func, n_workers=4)`: producer/consumer with `queue.Queue`: put all items in the queue, start `n_workers` threads that take items and store `worker_func(item)`; return results **sorted**.
9. `timed(func, *args, **kwargs)`: return `(result, seconds)`.

## How to check your work

```bash
cd "Day28 - Concurrency Lab"
python -m pytest -v
python concurrency.py        # runs the benchmark above
```

<details>
<summary>💡 Hints</summary>

* `with ThreadPoolExecutor(max_workers=10) as pool: return list(pool.map(lambda u: fake_download(u, delay), urls))`
* Process pools need picklable top level functions: pass `count_primes` itself, not a lambda.
* Stopping consumers: put one `None` "poison pill" per worker into the queue; a worker exits when it gets `None`.

</details>

## Stretch goals ⭐

1. Download real pages with `urllib.request` from a list of URLs (only sites you are allowed to scrape!).
2. Plot "time vs number of workers" for both thread and process pools (1, 2, 4, 8, 16).
3. Try Python 3.13's free threaded build (`python3.13t`) and rerun the prime benchmark with threads.

## Self-check questions

* Why do threads speed up downloads but not prime counting in standard Python?
* Why can `counter += 1` give the wrong result with threads, and how does a lock fix it?
* What does a process pool cost that a thread pool does not (start up, memory, pickling)?
