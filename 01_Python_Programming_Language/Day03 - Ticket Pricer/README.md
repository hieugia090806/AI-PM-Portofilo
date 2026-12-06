# Day 03: Ticket Pricer 🎟️

> **Phase 1: Foundations** · Level: Basic · Time: about 1 to 1.5 hours

## What you will build

A set of small "decision" functions: a cinema ticket price calculator, a leap year checker, a BMI classifier and a triangle classifier. Each one is all about **making decisions with `if`**.

## Concepts you will learn

| Concept | Quick example |
|---------|---------------|
| Comparison operators | `==  !=  <  <=  >  >=` |
| Chained comparison | `6 <= age <= 17` |
| Logical operators | `and`, `or`, `not` |
| `if / elif / else` | Only the **first** matching branch runs |
| Truthiness | `0`, `""`, `[]`, `None` are "falsy"; most other values are "truthy" |
| `in` for membership | `day in ("sat", "sun")` |
| String normalising | `day.strip().lower()` |
| Raising an error | `raise ValueError("height must be positive")` |

## Your tasks (in `ticket_pricer.py`)

1. `is_leap_year(year)`: divisible by 4, **except** centuries, **except** centuries divisible by 400. (`2024` yes, `1900` no, `2000` yes.)
2. `ticket_price(age, is_student=False, day="mon")` returns the price in VND:

   | Rule | Price |
   |------|-------|
   | age under 6 | `0` (free, no surcharge ever) |
   | 6 to 17 | `50_000` |
   | 65 and over | `60_000` |
   | adults (18 to 64) | `100_000`, or `80_000` if `is_student` |
   | weekend (`"sat"` or `"sun"`, any case, may have spaces) | add `20_000` to any non-free ticket |
   | negative age | `raise ValueError` |

3. `bmi_category(weight_kg, height_m)` returns `"Underweight"` (BMI < 18.5), `"Normal"` (< 25), `"Overweight"` (< 30) or `"Obese"`. BMI is `weight / height ** 2`. Non-positive inputs raise `ValueError`.
4. `triangle_type(a, b, c)` returns `"invalid"` (any side ≤ 0, or one side ≥ the sum of the other two), `"equilateral"`, `"isosceles"` or `"scalene"`.
5. `main()`: ask for age, student (y/n) and day, then print the ticket price.

## How to check your work

```bash
cd "Day03 - Ticket Pricer"
python -m pytest -v
python ticket_pricer.py
```

<details>
<summary>💡 Hints</summary>

* Order matters in `if / elif`: test the most specific case first.
* For the weekend surcharge, compute the base price first, then `if price > 0 and is_weekend: price += 20_000`.
* `_` inside numbers is just for readability: `100_000 == 100000`.

</details>

## Stretch goals ⭐

1. Add a "happy hour" rule: tickets before 12:00 are 30% off (add an `hour` parameter with a default).
2. Rewrite `triangle_type` so it first sorts the sides with `sorted()` and only checks `a + b <= c` once.
3. Use `match / case` (Python 3.10+) for the day of the week.

## Self-check questions

* What does `if x:` mean when `x` is an empty string? When `x` is `0`?
* Why is `if 6 <= age <= 17` nicer than `if age >= 6 and age <= 17`?
* What happens if you swap the order of two `elif` branches in `bmi_category`?
