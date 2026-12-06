# Day 26: Typed Event System 🏷️

> **Phase 3: Advanced** · Level: Advanced · Time: about 2 hours

## What you will build

A small notification system (an event bus with email and SMS notifiers plus some generic helpers) written with **full type hints** and checked by `mypy --strict`. Today the task is the types themselves: the starter file has **no annotations at all**, and you add them.

```python
bus: EventBus = EventBus()
bus.subscribe("grade_released", lambda payload: print(payload["unit"]))
bus.publish("grade_released", {"unit": "COS30082", "grade": "HD"})

notifiers: list[Notifier] = [EmailNotifier(), SmsNotifier()]
notify_all(notifiers, "0912345678", "Your HD is out!")   # works for anything with .send()
```

## Concepts you will learn

| Concept | Quick example |
|---------|---------------|
| Basic hints | `def f(name: str, age: int = 0) -> str:` |
| Built-in generics | `list[int]`, `dict[str, float]`, `tuple[int, str]` |
| Optional values | `str \| None` |
| `Callable` | `Callable[[dict[str, object]], None]` is "a function taking a dict, returning nothing" |
| `TypeVar` and `Generic` | `class Stack(Generic[T])`; or the new syntax `class Stack[T]` (Python 3.12+) |
| `Protocol` (structural typing) | "Anything with a `send` method": duck typing that mypy understands |
| `TypedDict` | A dict with known keys and value types |
| `Literal` | `Literal["email", "sms"]` allows only those exact values |
| `mypy --strict` | A static checker: finds bugs **without running** the code |

## Your tasks (in `typed_events.py`)

Add type hints to **every** function, method and attribute, then implement the TODOs:

1. `Stack` (generic in `T`): `push`, `pop` (empty raises `IndexError`), `peek` (returns `T | None`), `__len__`, `is_empty`.
2. `first(items)`: first element of a sequence or `None`. `first([1, 2])` must be typed as `int | None`.
3. `group_by(items, key)`: `{key(item): [items...]}`, generic in both the item type and the key type.
4. `Notifier` protocol: `channel: str` and `send(to: str, message: str) -> bool`.
5. `EmailNotifier.send`: succeeds (returns `True`) only if `to` contains `@`; stores sent messages in `self.outbox` as `(to, message)` tuples. `channel = "email"`.
6. `SmsNotifier.send`: succeeds only if `to` is 10 digits; messages longer than 160 characters are cut to 160. `channel = "sms"`.
7. `notify_all(notifiers, to, message)`: number of notifiers that succeeded.
8. `GradeEvent` `TypedDict`: `unit: str`, `grade: Literal["HD", "D", "C", "P", "N"]`, `score: float`.
9. `EventBus`: `subscribe(event, handler)`, `publish(event, payload)` returns how many handlers ran, `unsubscribe(event, handler)` returns `True` if it was removed.

## How to check your work

```bash
cd "Day26 - Typed Event System"
pip install mypy
python -m mypy --strict typed_events.py     # must print: Success: no issues found
python -m pytest -v                         # one test runs mypy for you
```

<details>
<summary>💡 Hints</summary>

* ```python
  T = TypeVar("T")
  K = TypeVar("K")
  def group_by(items: Iterable[T], key: Callable[[T], K]) -> dict[K, list[T]]: ...
  ```
* A `Protocol` class only declares signatures, with `...` as the body. Classes do **not** inherit from it; they just need matching methods.
* `Handler = Callable[[dict[str, object]], None]` is a **type alias** that keeps signatures short.
* `reveal_type(first([1, 2]))` makes mypy print the type it infers. Remove it afterwards.

</details>

## Stretch goals ⭐

1. Rewrite `Stack` and `group_by` with the Python 3.12 syntax `class Stack[T]:` and `def group_by[T, K](...)`.
2. Make `EventBus` generic over the payload type so `publish("grade", GradeEvent(...))` is fully checked.
3. Add `pyproject.toml` with a `[tool.mypy]` section so `mypy` runs strict by default.

## Self-check questions

* Type hints are not checked when the program runs. So why are they worth writing?
* What is the difference between inheritance (nominal typing) and a `Protocol` (structural typing)?
* Why is `list[Notifier]` fine but `list[EmailNotifier]` not accepted where `list[Notifier]` is expected? (Search "invariance".)
