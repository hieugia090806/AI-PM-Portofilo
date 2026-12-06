# Day 23: Lazy Data Pipeline 🌊

> **Phase 3: Advanced** · Level: Advanced · Time: about 2 hours

## What you will build

A toolkit of **lazy** building blocks you can chain together to process data that is too big for memory (a 10 GB log file, an endless sensor stream). Nothing is computed until someone asks for the next item.

```python
>>> lines = read_lines("huge.log")                  # nothing read yet
>>> errors = grep("ERROR", lines)                    # nothing read yet
>>> first_three = take(errors, 3)                    # reads only until 3 errors are found
>>> list(batched(range(7), 3))
[(0, 1, 2), (3, 4, 5), (6,)]
>>> take(fibonacci(), 10)
[0, 1, 1, 2, 3, 5, 8, 13, 21, 34]
```

## Concepts you will learn

| Concept | Quick example |
|---------|---------------|
| Iterable vs iterator | A list is iterable; `iter(list)` gives an iterator that remembers its position |
| The iterator protocol | `__iter__` returns the iterator, `__next__` returns the next item or raises `StopIteration` |
| Generator functions | Any function with `yield` returns a generator (a lazy iterator) |
| `yield from` | Delegate to another iterable (great for recursion) |
| Generator expressions | `(x * x for x in data)` |
| Infinite generators | `while True: yield ...` is fine when consumers stop early |
| `itertools` | `islice`, `chain`, `count`, `takewhile`, `groupby` |
| `collections.deque(maxlen=n)` | A fixed-size window that drops old items |
| Iterators are single use | Looping twice over the same generator gives nothing the second time |

## Your tasks (in `pipeline.py`)

1. `Countdown(start)`: an **iterator class** yielding `start, start - 1, ..., 1`. Implement `__iter__` and `__next__`.
2. `fibonacci()`: an **infinite** generator: 0, 1, 1, 2, 3, 5, ...
3. `take(iterable, n)`: the first `n` items as a list, using `itertools.islice`.
4. `read_lines(path)`: yield each line of a text file with whitespace stripped, skipping blank lines.
5. `grep(pattern, lines)`: yield lines containing `pattern`.
6. `batched(iterable, n)`: yield tuples of `n` items (the last one may be shorter); `n < 1` raises `ValueError`. Write it yourself (it is built into Python 3.12+ as `itertools.batched`).
7. `sliding_window(iterable, n)`: yield tuples of `n` consecutive items using a `deque(maxlen=n)`.
8. `running_average(numbers)`: yield the average so far after each number.
9. `flatten_deep(nested)`: yield every non-list item from arbitrarily nested lists, with `yield from` and recursion.
10. `unique(iterable)`: yield items the first time they are seen, keeping order.

## How to check your work

```bash
cd "Day23 - Lazy Data Pipeline"
python -m pytest -v
python pipeline.py
```

Some tests check **laziness**: they feed your functions an infinite generator or count how many items were pulled. If your code builds a full list first, those tests hang or fail.

<details>
<summary>💡 Hints</summary>

* `Countdown.__next__`: if `self.current <= 0`, `raise StopIteration`; otherwise return the current value and decrease it.
* `batched`: collect into a list; when it has `n` items, `yield tuple(chunk)` and start a new list. After the loop, yield the leftover if not empty.
* `flatten_deep`: `if isinstance(item, list): yield from flatten_deep(item) else: yield item`.

</details>

## Stretch goals ⭐

1. Measure memory: `sys.getsizeof([x for x in range(10**6)])` vs `sys.getsizeof(x for x in range(10**6))`.
2. Write a `tail(path, n)` function that returns the last `n` lines of a huge file using `deque(maxlen=n)`.
3. Use `itertools.groupby` to compute errors per minute from Day 20's log, lazily.

## Self-check questions

* What exactly happens when you call a generator function? When does its body start running?
* Why can you loop over a list twice but not over a generator?
* What does `yield from x` do that a `for` loop with `yield` does not (hint: `send`, return values)?
