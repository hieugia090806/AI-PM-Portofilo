# Day 16: Taylor Series and Approximation 🧮

> **Phase 2: Calculus and Optimisation** · ⏱️ 45 to 60 minutes

## What you will learn

Near a point, every smooth function looks like a polynomial: `f(x) ≈ f(a) + f'(a)(x − a) + ½ f''(a)(x − a)² + ...`. This **Taylor expansion** explains how calculators compute `eˣ` and `sin x`, why gradient descent works (it trusts the straight line approximation), and why **Newton's method** for optimisation (which trusts the parabola) converges in far fewer steps. Today you build the series, count how many terms you need, and race Newton against gradient descent.

## Concepts

| Concept | Formula |
|---------|---------|
| `eˣ` | `Σ xᵏ / k!` |
| `sin x` | `x − x³/3! + x⁵/5! − ...` |
| Linear (first order) | `f(a) + f'(a)(x − a)`: what gradient descent assumes |
| Quadratic (second order) | `+ ½ f''(a)(x − a)²` |
| Newton step for a minimum | jump to the bottom of that parabola: `x ← x − f'(x) / f''(x)` |

## Reading from your library 📚

* **EMAI**, Ch. 4 *Optimization for Neural Networks* (first and second order methods).
* 3Blue1Brown, *Essence of Calculus*, chapter 11 *Taylor series*.

## Your tasks (in `taylor.py`)

1. `exp_taylor(x, n_terms)`  2. `sin_taylor(x, n_terms)`
3. `terms_needed(series, exact, x, tol)`: the smallest number of terms with error below `tol`
4. `linear_approx(f, a, x)`  5. `quadratic_approx(f, a, x)` (derivatives by central differences)
6. `newton_minimize(f, x0, tol, max_iter)`: return `(x, steps)`
7. `gd_minimize(f, x0, lr, tol, max_iter)`: return `(x, steps)` (derivative numerically), for the race

## How to check your work

```bash
cd "Day16 - Taylor Series and Approximation"
python -m pytest -v
python taylor.py
```

<details>
<summary>💡 Hints</summary>

* Build terms with a running value instead of `x ** k / math.factorial(k)`: for `eˣ`, `term *= x / k`.
* For both minimisers, stop when the size of the step is below `tol` and count the steps you took.

</details>

## Stretch goals ⭐

1. Plot `sin x` with its Taylor polynomials of 1, 3, 5 and 7 terms over `[−2π, 2π]`.
2. Why does Newton fail on `f(x) = x⁴` starting at `x = 1`? (Hint: look at `f''` near 0.)

## Self-check questions

* If Newton's method is so fast, why does deep learning still use gradient descent? (Think about a model with a million weights and its Hessian.)
* Why does the Taylor series of `eˣ` need more terms for `x = 10` than for `x = 1`?
