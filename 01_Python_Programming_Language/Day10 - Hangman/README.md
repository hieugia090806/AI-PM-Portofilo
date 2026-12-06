# Day 10: Hangman 🪢 (Phase 1 milestone)

> **Phase 1: Foundations** · Level: Basic+ · Time: about 2 hours

## What you will build

The word guessing game, built from small, testable functions. Today you use **everything** from Days 01 to 09 together: strings, loops, conditionals, sets, functions and a game loop.

```
  +---+
  |   |
  O   |
 /|   |
      |
=========
Word:    p _ t _ o n
Guessed: e o p t n a
Wrong:   3/6
Your letter: h
```

## Concepts you will practise

| Concept | Where |
|---------|-------|
| `set` for guessed letters | Fast `in` checks, no duplicates |
| Returning a tuple `(ok, message)` | `validate_guess` |
| Mutating a set in place | `apply_guess` |
| Breaking a big program into small functions | The whole file |
| `random.choice` and dependency injection | `choose_word(words, rng)` lets tests control the "random" word |
| Constants in CAPITALS | `MAX_WRONG`, `STAGES` |

## Your tasks (in `hangman.py`)

1. `choose_word(words, rng=random)`: return a random word in **lower case** using `rng.choice`. Empty list raises `ValueError`.
2. `mask_word(word, guessed)`: show guessed letters and `_` for the rest, separated by spaces: `"p _ t _ o n"`.
3. `validate_guess(text, guessed)`: return `(True, letter)` for a valid new single letter (stripped, lower cased), otherwise `(False, reason)` with one of these reasons: `"Please type one letter."`, `"Letters only."`, `"Already guessed."`.
4. `apply_guess(word, guessed, letter)`: add the letter to `guessed` (in place) and return `True` if it is in the word.
5. `count_wrong(word, guessed)`: how many guessed letters are **not** in the word (hint: set difference `-`).
6. `is_won(word, guessed)`: every letter of the word was guessed (hint: `set(word) <= guessed`).
7. `is_lost(word, guessed, max_wrong=MAX_WRONG)`.
8. `main()`: the game loop with the drawing from `STAGES[count_wrong(...)]`.

## How to check your work

```bash
cd "Day10 - Hangman"
python -m pytest -v
python hangman.py
```

<details>
<summary>💡 Hints</summary>

* `mask_word`: `" ".join(ch if ch in guessed else "_" for ch in word)`.
* Show guessed letters sorted: `" ".join(sorted(guessed))`.
* The game loop is `while not is_won(...) and not is_lost(...):`.

</details>

## Stretch goals ⭐

1. Load words from a text file, one word per line (preview of Day 11).
2. Add categories (animals, countries, programming) and let the player choose.
3. Give a hint (reveal one letter) at the cost of one wrong guess.

## Phase 1 review ✅

Before moving to Phase 2, make sure you can explain without looking:

* `int` vs `float` vs `str` vs `bool`, and how to convert between them.
* `if / elif / else`, `for`, `while`, `break`, `continue`, `for ... else`.
* `list`, `tuple`, `dict`, `set` and when to use each.
* Functions: parameters, return values, defaults, `*args`, `**kwargs`.
