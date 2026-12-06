# Day 25: Context Managers 🧰

> **Phase 3: Advanced** · Level: Advanced · Time: about 1.5 hours

## What you will build

A set of `with` blocks that **always clean up after themselves**, even when something goes wrong: a timer, an error catcher, a "change folder and come back" helper, a crash safe file writer, temporary environment variables and a dict transaction that rolls back on failure.

```python
with Timer() as t:
    train_model()
print(f"took {t.elapsed:.2f}s")

with atomic_write("config.json") as f:   # if this crashes halfway,
    json.dump(settings, f)               # the old config.json is untouched

with Transaction(account) as acc:
    acc["balance"] -= 100
    raise RuntimeError("payment failed")  # account is restored automatically
```

## Concepts you will learn

| Concept | Quick example |
|---------|---------------|
| The `with` statement | Guarantees setup and cleanup around a block |
| `__enter__` / `__exit__` | `__enter__`'s return value is what `as` gives you |
| `__exit__(exc_type, exc, tb)` | Receives the exception (or `None`s); returning `True` swallows it |
| `contextlib.contextmanager` | Write a context manager as a generator: code before `yield` is setup, after is cleanup |
| `try / finally` around `yield` | Cleanup must run even if the block raised |
| `contextlib.ExitStack` | Manage a dynamic number of context managers |
| Atomic file replace | Write to a temp file, then `os.replace(temp, target)` |
| `copy.deepcopy` | A full copy, including nested lists and dicts |

## Your tasks (in `contexts.py`)

1. `Timer`: class based; `elapsed` is `None` inside the block and the duration in seconds after it. Does not swallow errors.
2. `Suppress(*exc_types)`: class based; swallows the listed exception types and stores the caught exception in `.error` (else `None`). Other errors pass through.
3. `working_directory(path)`: generator based; `os.chdir` into `path` and **always** go back to the previous folder.
4. `atomic_write(path, encoding="utf-8")`: generator based; yield a file object for a temporary file in the **same folder**; on success replace the target with it; on error delete the temp file and leave the target untouched.
5. `temp_env(**variables)`: set environment variables inside the block and restore the old state afterwards (variables that did not exist before must be removed again).
6. `Transaction(data)`: class based, for a `dict`; on an exception restore the dict **in place** to a deep copy of its state at entry and re-raise.
7. `read_all(paths)`: open every file with an `ExitStack` and return a list of their contents.

## How to check your work

```bash
cd "Day25 - Context Managers"
python -m pytest -v
python contexts.py
```

<details>
<summary>💡 Hints</summary>

* Generator based skeleton:
  ```python
  @contextmanager
  def working_directory(path):
      old = os.getcwd()
      os.chdir(path)
      try:
          yield
      finally:
          os.chdir(old)
  ```
* `atomic_write`: `tempfile.NamedTemporaryFile("w", dir=target.parent, delete=False, encoding=...)`; close it before `os.replace` (Windows will not replace an open file).
* Restoring a dict in place: `data.clear()` then `data.update(snapshot)`.

</details>

## Stretch goals ⭐

1. Make `Timer` also usable as a decorator (look at `contextlib.ContextDecorator`).
2. A `chunked_progress(total)` context manager that prints a progress bar as you update it.
3. Write `atomic_write` as a class and compare the readability of both styles.

## Self-check questions

* What three arguments does `__exit__` receive, and what are they when no error happened?
* Why must the `yield` in a `@contextmanager` usually sit inside `try / finally`?
* Why does writing to a temp file and then replacing make a write "atomic"?
