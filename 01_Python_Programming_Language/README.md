# 🐍 Python from Basic to Advanced in 30 Projects

A 30 day, project based path through the Python language. Every day is one small, complete project in its own folder with:

* **`README.md`**: what you build, the concepts, the exact tasks, hints, stretch goals and self-check questions.
* **a starter `.py` file**: function and class skeletons with `TODO` comments. You write the code.
* **a `test_*.py` file**: run it to grade yourself. All green ✅ means the day is done.

Every test suite has been checked against a reference solution, so if a test fails, the problem is in your code and not in the test.

## How to work through a day

1. Open the day's `README.md` and read **What you will build** and **Concepts**.
2. Open the starter file and replace every `raise NotImplementedError(...)` / `TODO` with your code. **Do not rename functions or parameters**: the tests use them.
3. Run the tests from inside the day's folder (quotes are needed because folder names contain spaces):
   ```bash
   cd "Day01 - Profile Card"
   python -m pytest -v
   ```
4. When everything is green, run the program itself, try a **Stretch goal**, answer the **Self-check questions** out loud, and tick the day in `PROGRESS.md`.
5. Stuck? Open the 💡 Hints section first. Still stuck? Ask Claude for a **hint**, not the full answer.

## One time setup

```bash
python --version                 # Python 3.11 or newer is required
python -m venv .venv
.venv\Scripts\activate           # Windows (macOS/Linux: source .venv/bin/activate)
pip install -r requirements.txt
```

Run **all** days at once from this top folder with `python -m pytest -q` (expect many failures until you finish the course!).

## Roadmap

### Phase 1: Foundations (Days 01 to 10)

| Day | Project | Main concepts |
|-----|---------|---------------|
| 01 | Profile Card | `print`, variables, types, `input`, f-strings, alignment |
| 02 | Bill Splitter | arithmetic, `//` and `%`, rounding, default parameters, returning tuples |
| 03 | Ticket Pricer | comparisons, `and/or/not`, `if/elif/else`, raising `ValueError` |
| 04 | Grade Calculator | `for` and `while` loops, accumulators, `break`/`continue` |
| 05 | Number Guessing Game | `while` game loops, `random`, `for ... else`, binary search |
| 06 | Pattern Printer | `range`, nested loops, primes, building strings |
| 07 | Text Toolkit | string methods, slicing, `ord`/`chr`, Caesar cipher |
| 08 | Expense Tracker | `list`, `dict`, `set`, `tuple`, comprehensions, `sorted` + `lambda` |
| 09 | Unit Converter | functions in depth: `*args`, `**kwargs`, keyword-only, closures |
| 10 | Hangman | 🏁 milestone: everything from Phase 1 in one game |

### Phase 2: Intermediate (Days 11 to 22)

| Day | Project | Main concepts |
|-----|---------|---------------|
| 11 | Expense Tracker v2 Files | `pathlib`, `with open`, `csv`, `json`, encodings |
| 12 | Safe Calculator | exceptions, custom exception hierarchy, `finally`, chaining |
| 13 | Unit Planner Package | modules, packages, relative imports, `__init__`, `python -m` |
| 14 | Word Frequency Analyzer | comprehensions, `zip`, `Counter`, `defaultdict` |
| 15 | Bank Account OOP | classes, `__init__`, `@property`, class/static methods, `__str__` |
| 16 | Library System | inheritance, abstract classes, polymorphism, dunder methods |
| 17 | Inventory Dataclasses | `@dataclass`, `field`, frozen objects, `Enum` |
| 18 | Regex Validators | `re`, named groups, `findall`, `sub`, `secrets` |
| 19 | Deadline Tracker | `datetime`, `timedelta`, `strptime/strftime`, time zones |
| 20 | Log File Analyzer | parsing real log files: regex + datetime + `Counter` |
| 21 | Habit Tracker CLI | `argparse` sub-commands, exit codes, JSON storage |
| 22 | SQLite Notes App | 🏁 milestone: `sqlite3`, SQL joins, transactions, SQL injection safety |

### Phase 3: Advanced (Days 23 to 30)

| Day | Project | Main concepts |
|-----|---------|---------------|
| 23 | Lazy Data Pipeline | iterator protocol, generators, `yield from`, `itertools` |
| 24 | Decorator Toolkit | closures, decorators, decorator factories, `functools.wraps` |
| 25 | Context Managers | `__enter__/__exit__`, `@contextmanager`, `ExitStack`, atomic writes |
| 26 | Typed Event System | type hints, generics, `Protocol`, `TypedDict`, `mypy --strict` |
| 27 | Bug Hunt with Pytest | you write the tests: fixtures, parametrize, mocks, coverage |
| 28 | Concurrency Lab | threads vs processes, the GIL, locks, queues |
| 29 | Async Data Fetcher | `asyncio`, `gather`, timeouts, semaphores, async queues |
| 30 | Capstone Task Manager | 🎓 a layered, installable app: models, SQLite, service, CLI, logging, tests |

Several projects build on earlier ones on purpose (08 → 11, 15 → 16 → 17, 21 → 30), so you will refactor and reuse your own code, just like at work.

## Folder notes

* `PROGRESS.md`: your checklist and learning journal.
* `conftest.py`: lets you run every day's tests from this top folder.
* The old `01_Basics_Grade_Calculator` and `02_Data_Structures_Expense_Tracker` folders were merged into **Day 04** and **Day 08**. If you wrote code there, copy it into the new starter files, then delete the old folders.
