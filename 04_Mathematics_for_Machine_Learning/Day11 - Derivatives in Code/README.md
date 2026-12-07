# Day 11: Derivatives in Code 🧋

> **Phase 2: Calculus and Optimisation** · ⏱️ 45 to 60 minutes

## What you will learn

A derivative is the **rate of change**: how much the output moves when you nudge the input. Training a model is nothing more than repeatedly asking "if I nudge this weight, does the loss go up or down?". Today you compute derivatives **numerically** (no symbolic algebra), measure how accurate different formulas are, and use derivatives twice: Newton's method to find roots, and choosing the **profit maximising price** for a bubble tea shop.

## Concepts

| Concept | Formula | Error shrinks like |
|---------|---------|--------------------|
| Forward difference | `(f(x + h) − f(x)) / h` | `h` |
| Central difference | `(f(x + h) − f(x − h)) / 2h` | `h²` (much better) |
| Second derivative | `(f(x + h) − 2 f(x) + f(x − h)) / h²` | `h²` |
| Tangent line at `a` | `y = f(a) + f'(a)(x − a)` |  |
| Newton's method | `x ← x − f(x) / f'(x)` |  |
| Optimum | at a maximum or minimum, `f'(x) = 0`: so run Newton on `f'` |  |

Too small an `h` is also bad: floating point round off takes over (try `h = 1e-12`).

## Reading from your library 📚

* **EMAI**, Ch. 4 *Optimization for Neural Networks* (the opening sections on derivatives and why optimisation needs them).
* 3Blue1Brown, *Essence of Calculus*, chapters 1 and 2.

## Your tasks (in `derivatives.py`)

1. `forward_difference(f, x, h)`  2. `central_difference(f, x, h)`
3. `error_table(f, df, x, hs)`: absolute errors of both methods for each `h`
4. `second_derivative(f, x, h)`
5. `tangent_line(f, a)`: return `(slope, intercept)`
6. `newton_root(f, x0, tol, max_iter)`: derivative from `central_difference`; raise `RuntimeError` if it does not converge
7. `best_price(cost, a, b)`: profit `(p − cost) · (a − b p)`; find where the derivative is zero

## How to check your work

```bash
cd "Day11 - Derivatives in Code"
python -m pytest -v
python derivatives.py
```

<details>
<summary>💡 Hints</summary>

* `best_price`: define `profit = lambda p: ...`, then `dprofit = lambda p: central_difference(profit, p)` and call `newton_root(dprofit, x0)`; a sensible start is the midpoint between `cost` and `a / b`.
* Return plain floats (`float(...)`).

</details>

## Stretch goals ⭐

1. Plot the `error_table` on log log axes for `h` from `1e-1` to `1e-14`. Where is the sweet spot, and why does it exist?
2. Check `best_price` with calculus by hand: differentiate the profit and solve. Do you get `(a / b + cost) / 2`?

## Self-check questions

* Why is the central difference more accurate than the forward difference?
* Why can Newton's method fail when `f'(x)` is close to 0?
