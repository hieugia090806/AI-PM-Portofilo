# Day 30: Capstone, Student Task Manager 🎓🚀

> **Phase 3: Advanced** · Level: Advanced · Time: 4 to 6 hours (spread it over a weekend)

## What you will build

A complete, **installable** command line app that manages your study tasks, built like a real project: a package with separate layers, a SQLite database, a service layer with business rules, an `argparse` CLI, logging, type hints, a `pyproject.toml` and a test suite. It pulls together almost every day of the course.

```
$ taskman add "COS30082 Assignment 2" --due 2026-12-12 --priority high --tag uni --tag ml
Added task #1: COS30082 Assignment 2
$ taskman add "Gym" --tag health
Added task #2: Gym
$ taskman agenda --days 7
#1  2026-12-12  HIGH    COS30082 Assignment 2   [ml, uni]
$ taskman done 1
Completed task #1: COS30082 Assignment 2
$ taskman stats
total 2 | done 1 | todo 1 | overdue 0 | completion 50.0%
```

## Architecture

```
Day30 - Capstone Task Manager/
├── pyproject.toml          ← package metadata, the `taskman` command, pytest + mypy settings
├── taskman/
│   ├── __init__.py         ← version + public API
│   ├── __main__.py         ← python -m taskman
│   ├── models.py           ← Task dataclass, Priority / Status enums        (Days 15 to 17)
│   ├── storage.py          ← TaskRepository: SQLite persistence               (Day 22)
│   ├── service.py          ← TaskService: business rules, "today" injected    (Days 19, 26)
│   └── cli.py              ← argparse CLI + logging                           (Day 21)
└── tests/
    ├── conftest.py         ← shared fixtures (given)
    └── test_taskman_*.py   ← one test file per layer (given)
```

Each layer only talks to the one below it: **cli → service → storage → models**. That is why each layer can be tested on its own.

## Your tasks

Work **bottom up** and run the tests for each layer as you go, e.g. `python -m pytest tests/test_taskman_models.py -v`.

### 1. `models.py`
* `Priority` (`IntEnum`: `LOW=1`, `MEDIUM=2`, `HIGH=3`) and `Status` (`TODO`, `DONE`) are given.
* `Priority.parse(value)`: accept a `Priority`, an `int` (1 to 3) or a name in any case (`"high"`); anything else raises `ValueError`.
* `Task.__post_init__`: strip the title (empty raises `ValueError`); convert `priority` with `Priority.parse`; convert `status` given as a string; tags become lower case, stripped, unique and sorted.
* `Task.is_overdue(today)`: has a due date before `today` **and** is not done.

### 2. `storage.py`
* The schema and the `_row_to_task` helper are given.
* `add(task)` returns a **new** `Task` with the database id (use `dataclasses.replace`). Tags are stored as one comma separated text column.
* `get(task_id)`, `list(status=None, tag=None)` (ordered by id), `update(task)` (returns `True` if a row changed), `delete(task_id)`.

### 3. `service.py`
* `TaskService(repo, today=date.today)`: `today` is a **function**, so tests can freeze time.
* `add(title, due=None, priority="medium", tags=())`: a due date in the past raises `ValueError`. Logs `"Added task #id"` at INFO level.
* `complete(task_id)` / `reopen(task_id)`: unknown id raises `KeyError`. Return the updated task.
* `overdue()`: overdue tasks, oldest due date first.
* `agenda(days=7)`: TODO tasks due from today up to `today + days` (inclusive), sorted by due date, then higher priority first, then id.
* `stats()`: `{"total", "done", "todo", "overdue", "completion_rate"}` where the rate is a percentage rounded to 1 decimal (0.0 when there are no tasks).

### 4. `cli.py`
* `build_parser()`: global `--db` (default `tasks.db`) and `-v/--verbose`; sub-commands `add` (`--due`, `--priority`, repeatable `--tag`), `list` (`--status`, `--tag`), `done ID`, `agenda` (`--days`, default 7), `stats`.
* `main(argv=None, service=None)`: build a service from `--db` unless one is passed in (tests pass one). Print the messages shown above. Errors (`ValueError`, `KeyError`) print `Error: ...` to stderr and return `1`.
* Configure `logging.basicConfig` with level `DEBUG` when `--verbose`, else `WARNING`.

## How to check your work

```bash
cd "Day30 - Capstone Task Manager"
python -m pytest -v                 # all layers
pip install -e .                    # install your package in editable mode
taskman --help                      # the command now works from anywhere!
python -m mypy taskman              # optional: strict type checking (settings in pyproject.toml)
```

<details>
<summary>💡 Hints</summary>

* `Status("done")` converts a string to the enum member; `Priority["HIGH"]` looks up by name.
* `list` in the repository: build the SQL `WHERE` clause from parts and parameters, e.g. `where, params = [], []`. For tags, `',' || tags || ',' LIKE ?` with `f"%,{tag},%"` matches whole tags only.
* Sorting the agenda: `key=lambda t: (t.due, -t.priority, t.id)`.
* `logger = logging.getLogger(__name__)` at the top of each module, then `logger.info(...)`.

</details>

## Stretch goals ⭐

1. Add `taskman export --format csv|json` using Day 11.
2. Recurring tasks ("every Monday") with Day 19's `next_weekday`.
3. Publish the project on GitHub with a CI workflow that runs `pytest` and `mypy` on every push, and put the link in your portfolio.
4. Build a web API for it with FastAPI, reusing `TaskService` unchanged. That proves the layering works!

## Course review 🏁

If you can build this capstone without peeking, you have covered Python from variables to async. Update `PROGRESS.md`, write a short reflection in its notes section, and push everything to GitHub. 🎉
