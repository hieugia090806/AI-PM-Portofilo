# Day 05: Number Guessing Game 🎲

> **Phase 1: Foundations** · Level: Basic · Time: about 1.5 hours

## What you will build

The classic game: the computer picks a secret number from 1 to 100 and you guess until you get it, with "too low / too high" hints and a limited number of attempts. Then you flip it around and make the **computer** guess your number in at most 7 tries using binary search.

```
I picked a number between 1 and 100. You have 7 attempts.
Guess #1: 50
  Too high!
Guess #2: 25
  Too low!
Guess #3: 37
  🎉 Correct! You got it in 3 attempts.
Play again? (y/n): n
```

## Concepts you will learn

| Concept | Quick example |
|---------|---------------|
| `while` loop with a condition | `while attempts < max_attempts:` |
| `break` | Leave the loop as soon as the guess is correct |
| `for ... else` | The `else` runs only if the loop finished **without** `break` |
| `range()` | `range(1, 8)` gives 1, 2, ..., 7 |
| `import random` | `random.randint(1, 100)` (both ends included) |
| Reproducible randomness | `random.seed(42)` makes "random" results repeatable for testing |
| `str.isdigit()` | `"42".isdigit()` is `True`; `"4a".isdigit()` is `False` |
| `None` | A special value meaning "nothing", check with `is None` |

## Your tasks (in `guessing_game.py`)

1. `check_guess(secret, guess)` returns `"too low"`, `"too high"` or `"correct"`.
2. `parse_guess(text, low=1, high=100)` returns the guess as an `int`, or `None` if the text is not a whole number or is outside `low..high`. Spaces around the number are fine.
3. `max_attempts_needed(low, high)` returns how many guesses a perfect binary search needs. Use a `while` loop: start with `size = high - low + 1`, keep halving (`size //= 2`) and counting until `size` is 0. For 1..100 the answer is 7.
4. `play_round(secret, guesses)` takes a list of guesses and returns the attempt number (1 based) of the first correct guess, or `-1` if none is correct. Use `for ... else`.
5. `computer_guesses(secret, low=1, high=100)` returns the **list of guesses** the computer makes with binary search: guess the middle `(low + high) // 2`, then move `low` or `high` based on the hint.
6. `main()`: play the human version with `max_attempts_needed` attempts and offer "Play again?".

## How to check your work

```bash
cd "Day05 - Number Guessing Game"
python -m pytest -v
python guessing_game.py
```

<details>
<summary>💡 Hints</summary>

* `for ... else`:
  ```python
  for i, g in enumerate(guesses, start=1):
      if g == secret:
          return i
  else:
      return -1
  ```
  (Inside a function, a plain `return -1` after the loop works too. Try both!)
* Binary search: if the guess was too low, the new range is `guess + 1 .. high`.

</details>

## Stretch goals ⭐

1. Add difficulty levels: easy (1 to 50, 10 tries), normal, hard (1 to 1000).
2. Keep the best score of the session and print it at the end.
3. Show a "hot / warm / cold" hint depending on how far the guess is.

## Self-check questions

* When does the `else` of a `for` loop run?
* Why can a computer always win in 7 guesses for 1..100? How many for 1..1,000,000?
* Why do tests use `random.seed()` or pass the secret in directly instead of using real randomness?
