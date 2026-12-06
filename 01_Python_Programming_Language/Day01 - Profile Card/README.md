# Day 01: Profile Card 🪪

> **Phase 1: Foundations** · Level: Absolute basic · Time: about 1 hour

## What you will build

A tiny program that asks for your name, birth year, university and course, then prints a neat profile card:

```
+--------------------------------------+
| Name       : Hieu                    |
| Age        : 20                      |
| University : Swinburne               |
| Course     : Computer Science        |
+--------------------------------------+
Hello, Hieu! Welcome to Python.
You will turn 30 in 10 years.
```

## Concepts you will learn

| Concept | Quick example |
|---------|---------------|
| `print()` and comments | `print("Hi")  # this is a comment` |
| Variables | `name = "Hieu"`, `age = 20` |
| Basic types | `str`, `int`, `float`, `bool`; check with `type(x)` |
| `input()` always returns `str` | `year = int(input("Year: "))` |
| Type conversion | `int("2006")`, `str(20)`, `float("3.5")` |
| f-strings | `f"Hi {name}, you are {age}"` |
| f-string alignment | `f"{name:<10}|"` pads to 10 characters, left aligned |
| Functions (preview) | `def f(x): return x + 1`. Today you only fill in the body; Day 09 goes deep. |

## Your tasks (in `profile_card.py`)

1. `make_greeting(name)` returns `"Hello, <name>! Welcome to Python."`
2. `calculate_age(birth_year, current_year)` returns the age as an `int` (ignore birthdays, just subtract).
3. `years_until(target_age, age)` returns how many years until `target_age`.
4. `type_name(value)` returns the type name of any value as text, for example `type_name(3.5)` gives `"float"`. Hint: `type(value).__name__`.
5. `format_profile(name, age, university, course)` returns the card as **one string** (lines joined with `"\n"`). Every row is 40 characters wide, exactly like the example above.
6. `main()` asks the user for the inputs, then prints the card, the greeting and the "turn 30" line.

> 💡 **return vs print**: the functions in tasks 1 to 5 must `return` a value. Only `main()` prints. Tests can check returned values, they cannot see what you print.

## How to check your work

```bash
cd "Day01 - Profile Card"
python -m pytest -v        # all tests should be green
python profile_card.py     # try the real program
```

<details>
<summary>💡 Hints (open only if stuck)</summary>

* Width 40 means: `"| " + content padded to 36 + " |"`. Build content with `f"{'Name':<10} : {name}"`, then pad it with `f"{content:<36}"`.
* The border line is `"+" + "-" * 38 + "+"`. Yes, you can multiply strings.
* Join lines: `"\n".join([line1, line2, line3])`.

</details>

## Stretch goals ⭐

1. Ask for the birth **month** too, and compute the exact age based on today's month (you will learn `datetime` properly on Day 19).
2. If the name is longer than 24 characters, cut it and add `...`.
3. Print the card in a different style, for example with `═` and `║` box characters.

## Self-check questions

* What does `input()` return if the user types `2006`? Why do we need `int()`?
* What is the difference between `"5" + "5"` and `5 + 5`?
* Why does `print(make_greeting("A"))` show text, while `make_greeting("A")` alone in a script shows nothing?
