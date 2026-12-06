# Day 12: Safe Calculator 🧮

> **Phase 2: Intermediate** · Level: Intermediate · Time: about 1.5 hours

## What you will build

A calculator that **never crashes**. It reads expressions like `12 / 4` or `2 ** 10`, and every possible mistake (bad numbers, unknown operators, division by zero, too many wrong attempts) becomes a clear, custom error.

```
calc> 12 / 4
3.0
calc> 5 / 0
⚠ Cannot divide by zero
calc> 3 plus 4
⚠ Unknown operator: 'plus'
calc> hello
⚠ Expected 'number operator number', got 'hello'
```

## Concepts you will learn

| Concept | Quick example |
|---------|---------------|
| `try / except` | Catch a specific error type, never a bare `except:` |
| Several `except` blocks | `except ValueError: ...` then `except ZeroDivisionError: ...` |
| `else` and `finally` | `else` runs when nothing failed; `finally` **always** runs |
| `raise` | `raise ValueError("bad input")` |
| Custom exceptions | `class CalculatorError(Exception): pass` |
| Exception hierarchy | Catching `CalculatorError` also catches its subclasses |
| Exception chaining | `raise InvalidInputError(...) from err` keeps the original cause |
| EAFP vs LBYL | "Easier to Ask Forgiveness than Permission": try it and handle failure |

## Your tasks (in `calculator.py`)

The error classes are already declared for you:

```
CalculatorError
├── InvalidInputError
└── DivisionByZeroError
```

1. `parse_number(text)`: return a `float`. If it fails, raise `InvalidInputError` **chained** from the original `ValueError`.
2. `calculate(a, op, b)`: support `+ - * / // % **`. Division by zero (for `/`, `//` and `%`) raises `DivisionByZeroError("Cannot divide by zero")`. Unknown operator raises `InvalidInputError(f"Unknown operator: '{op}'")`.
3. `evaluate(expression)`: split into exactly 3 parts (`"3 + 4"`), parse both numbers and calculate. Wrong number of parts raises `InvalidInputError(f"Expected 'number operator number', got '{expression}'")`.
4. `safe_evaluate(expression)`: return `(result, None)` on success or `(None, message)` on any `CalculatorError`. It must **not** catch other exceptions.
5. `evaluate_with_log(expression, log)`: append `"start: <expr>"` to `log`, evaluate, and **always** append `"end: <expr>"` using `finally`, even when it raises.
6. `ask_number(prompt, input_func=input, max_tries=3)`: keep asking until a valid number; after `max_tries` failures raise `CalculatorError("Too many invalid attempts")`.
7. `main()`: the `calc>` loop (type `q` to quit).

## How to check your work

```bash
cd "Day12 - Safe Calculator"
python -m pytest -v
python calculator.py
```

<details>
<summary>💡 Hints</summary>

* A dict of operations keeps `calculate` short:
  `OPS = {"+": lambda a, b: a + b, ...}`
* Chaining:
  ```python
  try:
      return float(text)
  except ValueError as err:
      raise InvalidInputError(f"Not a number: '{text}'") from err
  ```
* `input_func=input` means tests can pass a fake function instead of typing.

</details>

## Stretch goals ⭐

1. Support a memory: `ans + 5` reuses the previous result.
2. Allow expressions without spaces like `3+4` (Day 18 regex will make this easy).
3. Keep a history and print it with `history`.

## Self-check questions

* Why is a bare `except:` dangerous? What does it accidentally catch?
* What is the difference between `else` and `finally` in a `try` statement?
* What does `raise ... from err` add to the error message you see?
