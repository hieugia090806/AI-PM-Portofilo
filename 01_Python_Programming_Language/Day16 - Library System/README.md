# Day 16: Library System 📚

> **Phase 2: Intermediate** · Level: Intermediate+ · Time: about 2 hours

## What you will build

A library with different kinds of items (books, DVDs, magazines) that share common behaviour but differ in the details: how long you can borrow them, and how much a late return costs. You will design a small **class hierarchy** and make your objects work with Python's built-in syntax (`len()`, `in`, `for`, `sorted()`, `==`).

```
LibraryItem (abstract)
├── Book       loan 21 days, late fee 0.50 / day
├── Dvd        loan 7 days,  late fee 1.00 / day
└── Magazine   cannot be borrowed
```

```python
>>> lib = Library()
>>> lib.add(Book("B1", "Clean Code", 2008, author="Robert Martin"))
>>> len(lib), "B1" in lib
(1, True)
>>> lib.checkout("B1", "Hieu", today=date(2026, 12, 1))
datetime.date(2026, 12, 22)
>>> lib.return_item("B1", returned_on=date(2026, 12, 25))
1.5
```

## Concepts you will learn

| Concept | Quick example |
|---------|---------------|
| Inheritance | `class Book(LibraryItem):` |
| `super()` | `super().__init__(item_id, title, year)` |
| Method overriding | Each subclass defines its own `loan_days` |
| Polymorphism | `item.loan_days` works for any item, whatever its type |
| Abstract base classes | `from abc import ABC, abstractmethod`; cannot create a plain `LibraryItem` |
| Dunder methods | `__len__`, `__contains__`, `__iter__`, `__eq__`, `__lt__`, `__repr__` |
| `isinstance` | `isinstance(x, LibraryItem)` |
| `datetime.date` and `timedelta` (preview) | `date(2026, 12, 1) + timedelta(days=21)` |
| Composition | A `Library` **has** items (it is not an item) |

## Your tasks (in `library.py`)

1. `LibraryItem.__init__(item_id, title, year)`: store them, plus `borrower = None` and `due_date = None`. Make `loan_days` an **abstract** property.
2. `is_available` property: `True` when nobody has borrowed it.
3. `late_fee_per_day` class attribute: `0.0` on the base class, overridden by subclasses.
4. `__eq__`: two items are equal when their `item_id`s are equal. `__lt__`: compare by `title` (so `sorted(items)` sorts by title). `__repr__`: `"Book('B1', 'Clean Code')"` (use the real class name: `type(self).__name__`).
5. `Book(item_id, title, year, author)`: 21 days, fee `0.5`. `Dvd(item_id, title, year, minutes)`: 7 days, fee `1.0`. `Magazine(item_id, title, year, issue)`: `loan_days` is `0`.
6. `Library`: `add(item)` (duplicate id raises `ValueError`), `__len__`, `__contains__` (works with an id **or** an item), `__iter__` (items in the order added).
7. `checkout(item_id, member, today)`: unknown id raises `KeyError`; not available or not loanable (`loan_days == 0`) raises `ValueError`. Set borrower and due date and return the due date.
8. `return_item(item_id, returned_on)`: return the late fee (`days late × fee per day`, never negative) and make the item available again. Returning an item that is not borrowed raises `ValueError`.
9. `search(keyword)`: items whose title contains the keyword (case insensitive), sorted by title.
10. `count_by_type()`: `{"Book": 2, "Dvd": 1, ...}`.

## How to check your work

```bash
cd "Day16 - Library System"
python -m pytest -v
python library.py
```

<details>
<summary>💡 Hints</summary>

* Abstract property:
  ```python
  @property
  @abstractmethod
  def loan_days(self): ...
  ```
* Store items in a dict `{item_id: item}`; dicts keep insertion order, which makes `__iter__` easy: `return iter(self._items.values())`.
* `__eq__` should return `NotImplemented` when the other object is not a `LibraryItem`.

</details>

## Stretch goals ⭐

1. Members can borrow at most 3 items at once.
2. Add a reservation queue per item (`collections.deque`).
3. `overdue_items(today)` returns every item past its due date, oldest first.

## Self-check questions

* What is the difference between "is-a" (inheritance) and "has-a" (composition)? Which one is `Library`?
* Why can you not create `LibraryItem(...)` directly?
* If you define `__eq__`, what happens to `__hash__`? Why does that matter for sets and dict keys?
