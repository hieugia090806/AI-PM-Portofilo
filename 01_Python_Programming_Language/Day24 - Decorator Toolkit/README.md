# Day 24: Decorator Toolkit 🎀

> **Phase 3: Advanced** · Level: Advanced · Time: about 2 hours

## What you will build

Your own versions of the decorators that frameworks like Flask, FastAPI and pytest are full of: timing, logging, retrying, caching, input validation and a plugin registry.

```python
@retry(times=3, exceptions=(ConnectionError,))
@timer
def fetch_grades(student_id):
    ...

@register("csv")
def export_csv(data): ...

>>> fetch_grades.timings        # seconds of each call
[0.201, 0.198]
>>> REGISTRY["csv"] is export_csv
True
```

## Concepts you will learn

| Concept | Quick example |
|---------|---------------|
| Functions are objects | Pass them, return them, store attributes on them |
| Closures | An inner function remembers variables of the outer one |
| `nonlocal` | Rebind a variable of the enclosing function |
| Decorator = function that takes a function and returns a function | `@timer` is the same as `f = timer(f)` |
| `*args, **kwargs` forwarding | The wrapper accepts and passes on any arguments |
| `functools.wraps` | Keeps the original `__name__` and `__doc__` |
| Decorator factories | `@retry(times=3)` calls `retry(times=3)` first, which returns the real decorator |
| Stacking decorators | Applied bottom to top |
| `functools.lru_cache` | The built-in memoizer to compare with yours |

## Your tasks (in `decorators.py`)

1. `make_counter()`: return a function that returns `1, 2, 3, ...` on each call (closure + `nonlocal`).
2. `timer(func)`: decorator that measures each call with `time.perf_counter()` and appends the seconds to `wrapper.timings` (a list attribute on the wrapper).
3. `log_calls(log)`: decorator **factory**; each call appends `"add(2, 3) -> 5"` to the given list. Keyword arguments appear as `name=value` after positional ones: `"greet('An', punct='!') -> 'Hi An!'"` (use `repr` for values).
4. `retry(times=3, exceptions=(Exception,))`: call again when one of `exceptions` is raised, up to `times` attempts in total, then re-raise the last error. Other exceptions are not retried.
5. `memoize(func)`: cache results by positional arguments in `wrapper.cache` (a dict).
6. `validate_positive(func)`: raise `ValueError` if any positional or keyword argument that is an `int` or `float` is negative.
7. `register(name)`: decorator factory that stores the function in `REGISTRY[name]` and returns the function **unchanged**. A duplicate name raises `ValueError`.
8. Every decorator that wraps must use `functools.wraps`.

## How to check your work

```bash
cd "Day24 - Decorator Toolkit"
python -m pytest -v
python decorators.py
```

<details>
<summary>💡 Hints</summary>

* The shape of every decorator:
  ```python
  def deco(func):
      @functools.wraps(func)
      def wrapper(*args, **kwargs):
          # before
          result = func(*args, **kwargs)
          # after
          return result
      return wrapper
  ```
* A factory adds one more level: `def retry(times, exceptions): def deco(func): ... return deco`.
* Formatting arguments: `parts = [repr(a) for a in args] + [f"{k}={v!r}" for k, v in kwargs.items()]`.

</details>

## Stretch goals ⭐

1. Add a `delay` with exponential backoff to `retry` (`0.1, 0.2, 0.4, ...` seconds).
2. `rate_limit(calls, per_seconds)` that raises an error when a function is called too often.
3. Write `timer` as a **class** with `__call__` and compare.

## Self-check questions

* In what order do stacked decorators run? Draw it for `@retry` on top of `@timer`.
* What breaks if you forget `functools.wraps`? (Try `help(fetch_grades)`.)
* Why does `memoize` only work for functions whose arguments are hashable?
