# Day 02: Bill Splitter 🧾

> **Phase 1: Foundations** · Level: Basic · Time: about 1 hour

## What you will build

A calculator for eating out with friends: add a tip, split the bill, convert AUD to VND, work out which notes to pay with, and format a duration.

```
Bill (AUD): 120
Tip %: 10
People: 4
Tip            : 12.00 AUD
Per person     : 33.00 AUD  (≈ 544,500 VND)
Pay 544,500 VND with: 1 x 500k, 0 x 200k, 0 x 100k, 0 x 50k, 2 x 20k, 0 x 10k, leftover 4,500
```

## Concepts you will learn

| Concept | Quick example |
|---------|---------------|
| Arithmetic | `+ - * /` and `**` (power): `2 ** 3` is `8` |
| Floor division | `17 // 5` is `3` |
| Modulo (remainder) | `17 % 5` is `2` |
| `int` vs `float` | `/` always gives a float: `10 / 2` is `5.0` |
| Rounding | `round(3.14159, 2)` is `3.14`; `round(2.5)` is `2` (banker's rounding!) |
| Default parameters | `def split(bill, people, tip=0):` |
| Returning several values | `return a, b` gives a **tuple** `(a, b)` |
| Number formatting | `f"{1234567:,}"` gives `1,234,567`; `f"{3.5:.2f}"` gives `3.50`; `f"{7:02d}"` gives `07` |

## Your tasks (in `bill_splitter.py`)

1. `calculate_tip(bill, tip_percent)` returns the tip rounded to 2 decimals.
2. `split_bill(bill, people, tip_percent=0)` returns what each person pays (bill plus tip, divided by people), rounded to 2 decimals.
3. `aud_to_vnd(amount, rate=16500)` returns the amount in VND as an `int`, rounded to the nearest đồng.
4. `make_change(amount_vnd)` returns a tuple `(n500k, n200k, n100k, n50k, n20k, n10k, leftover)`: how many of each note to use (largest first), plus what is left below 10,000. Use only `//` and `%`, no loops.
5. `seconds_to_hms(seconds)` returns a string `"HH:MM:SS"`, for example `3725` gives `"01:02:05"`.
6. `main()` asks for bill, tip % and people, then prints the summary shown above.

## How to check your work

```bash
cd "Day02 - Bill Splitter"
python -m pytest -v
python bill_splitter.py
```

<details>
<summary>💡 Hints</summary>

* `make_change`: `n500 = amount // 500000`, then `amount = amount % 500000`, then repeat for the next note.
* `seconds_to_hms`: hours are `seconds // 3600`; the rest is `seconds % 3600`; minutes are `rest // 60`.
* Pad with zeros: `f"{h:02d}:{m:02d}:{s:02d}"`.

</details>

## Stretch goals ⭐

1. Let some friends pay a different share, for example someone who only had a drink pays 50%.
2. Round each person's share **up** to the nearest 1,000 VND (look at `math.ceil`).
3. Print the "pay with" line hiding notes with a zero count.

## Self-check questions

* What is `7 / 2`, `7 // 2`, `7 % 2` and `-7 // 2`?
* Why is `0.1 + 0.2 == 0.3` `False`? How should you compare money in real software?
* What does a function return if you write `return a, b`?
