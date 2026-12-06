# Day 13: Unit Planner Package 📦

> **Phase 2: Intermediate** · Level: Intermediate · Time: about 1.5 hours

## What you will build

A small **package** that helps plan Swinburne units: read unit codes, check prerequisites and count credit points. Instead of one big file, the code is split into modules inside a folder, the way real projects are organised.

```
Day13 - Unit Planner Package/
├── planner/
│   ├── __init__.py      ← makes "planner" a package and chooses what it exports
│   ├── __main__.py      ← runs when you type: python -m planner
│   ├── catalog.py       ← the data (given)
│   ├── codes.py         ← functions about unit codes
│   └── plan.py          ← functions about study plans (uses codes.py)
└── test_planner.py
```

```
$ python -m planner INF10025
Completed: COS10009, COS20007, INF10025
COS30082 Applied Machine Learning   level 3  ✅ can enrol
COS40005 Computing Technology Project A   level 4  ❌ missing: COS30082
COS40007 Artificial Intelligence for Engineering   level 4  ❌ missing: COS30082
Total credit points completed: 37.5
```

## Concepts you will learn

| Concept | Quick example |
|---------|---------------|
| Module | Any `.py` file; `import math` loads `math.py` |
| Package | A folder with an `__init__.py` |
| Import styles | `import planner`, `from planner import codes`, `from planner.codes import unit_level` |
| Relative imports | Inside a package: `from .codes import unit_level`, `from .catalog import UNITS` |
| `__init__.py` re-exports | `from .plan import can_enrol` lets users write `from planner import can_enrol` |
| `__all__` | The list of public names for `from planner import *` |
| `__name__ == "__main__"` | True only when a file is run directly, not when imported |
| `python -m package` | Runs `package/__main__.py` |
| `sys.argv` | The command line arguments as a list of strings |

## Your tasks

**`planner/codes.py`**

1. `is_valid_code(code)`: 3 upper case letters followed by 5 digits, e.g. `COS30082`.
2. `split_code(code)`: return `("COS", "30082")`; invalid code raises `ValueError`.
3. `unit_level(code)`: the first digit as `int` (`COS30082` is level 3).

**`planner/plan.py`**

4. `missing_prerequisites(code, completed)`: a **sorted list** of prerequisites of `code` (from `UNITS`) that are not in `completed`. Unknown unit raises `KeyError`.
5. `can_enrol(code, completed)`: `True` if nothing is missing **and** the unit is not already completed.
6. `total_credit_points(completed)`: sum of credit points of the completed units.
7. `units_by_level(codes)`: `{level: [codes sorted]}` with levels in ascending order.

**`planner/__init__.py`**

8. Re-export `is_valid_code`, `unit_level`, `can_enrol`, `missing_prerequisites`, `total_credit_points` and set `__all__`.

**`planner/__main__.py`** is given. Read it to see how `sys.argv` works.

## How to check your work

```bash
cd "Day13 - Unit Planner Package"
python -m pytest -v
python -m planner INF10025
```

<details>
<summary>💡 Hints</summary>

* `is_valid_code`: `len(code) == 8 and code[:3].isalpha() and code[:3].isupper() and code[3:].isdigit()`.
* In `plan.py` write `from .catalog import UNITS` and `from .codes import unit_level`. The dot means "from this package".
* A circular import happens when `a.py` imports `b.py` and `b.py` imports `a.py`. Keep `codes.py` free of imports from `plan.py`.

</details>

## Stretch goals ⭐

1. Add `planner/io.py` that loads the catalog from a JSON file instead of `catalog.py`.
2. `suggest_next(completed)`: every unit you can enrol in right now, lowest level first.
3. Make the package installable with a `pyproject.toml` (Day 30 does this properly).

## Self-check questions

* What happens when you run `python planner/plan.py` directly, and why does it fail with relative imports?
* What is the difference between a module and a package?
* When Python runs `import planner`, which file executes first?
