# Day 09: Unit Converter 📏

> **Phase 1: Foundations** · Level: Basic+ · Time: about 1.5 hours

## What you will build

A converter library for temperature and length, plus a handful of small functions that show off **everything Python functions can do**: default values, `*args`, `**kwargs`, keyword-only parameters, functions as values and closures.

```
>>> convert_temperature(100, "C", "F")
212.0
>>> convert_length(5, "km", "mi")
3.1069
>>> average(8, 9, 10)
9.0
>>> double = make_multiplier(2); double(21)
42
```

## Concepts you will learn

| Concept | Quick example |
|---------|---------------|
| Parameters vs arguments | `def f(x)` has a parameter; `f(5)` passes an argument |
| Default values | `def greet(name, greeting="Hi"):` |
| Keyword arguments | `greet(name="An", greeting="Yo")` |
| `*args` (any number of positional args, a tuple) | `def total(*nums): return sum(nums)` |
| `**kwargs` (any number of keyword args, a dict) | `def profile(**info): ...` |
| Keyword-only parameters | `def f(price, *, percent=10)` means `percent` must be named |
| Docstrings | The first string in a function; shown by `help(f)` |
| Scope (LEGB) | Local, Enclosing, Global, Built-in |
| Functions are objects | Pass them around, return them, store them in a dict |
| Closures and `lambda` | `def make_adder(n): return lambda x: x + n` |

## Your tasks (in `unit_converter.py`)

1. `convert_temperature(value, from_unit, to_unit)`: units are `"C"`, `"F"`, `"K"` (any case). Convert to Celsius first, then to the target. Round to 2 decimals. Unknown unit raises `ValueError`.
2. `convert_length(value, from_unit, to_unit)`: use the `LENGTH_TO_METRES` dict. Round to 4 decimals. Unknown unit raises `ValueError`.
3. `average(*numbers)`: average of any number of arguments; no arguments gives `0.0`.
4. `build_profile(name, **details)`: return a dict with `"name"` plus everything in `details`.
5. `apply_discount(price, *, percent=10, max_discount=None)`: discount by `percent`, but never more than `max_discount` (if given). Round to 2 decimals. Calling `apply_discount(100, 20)` must fail (that is what `*` does, nothing to code).
6. `make_multiplier(factor)`: return a **new function** that multiplies its input by `factor`.
7. `compose(f, g)`: return a function that computes `f(g(x))`.
8. `main()`: a small menu for temperature and length conversion.

## How to check your work

```bash
cd "Day09 - Unit Converter"
python -m pytest -v
python unit_converter.py
```

<details>
<summary>💡 Hints</summary>

* Temperature: to Celsius from F is `(f - 32) * 5 / 9`, from K is `k - 273.15`. From Celsius to F is `c * 9 / 5 + 32`.
* Length: `metres = value * LENGTH_TO_METRES[from_unit]`, then `metres / LENGTH_TO_METRES[to_unit]`.
* `build_profile` can be one line: `return {"name": name, **details}`.
* `make_multiplier`: define an inner `def multiply(x): ...` and `return multiply` (without brackets!).

</details>

## Stretch goals ⭐

1. Add weight (`g`, `kg`, `lb`, `oz`) by **reusing** the same idea with a second dict.
2. Make a single `convert(value, from_unit, to_unit)` that figures out the category by itself.
3. Write a `counter()` closure that returns how many times it has been called (look at `nonlocal`).

## Self-check questions

* Inside `def f(*args, **kwargs)`, what are the types of `args` and `kwargs`?
* Why is `make_multiplier(2)` a function, while `make_multiplier(2)(5)` is a number?
* What does LEGB stand for, and what does the `global` keyword do? Why is it usually a bad idea?
