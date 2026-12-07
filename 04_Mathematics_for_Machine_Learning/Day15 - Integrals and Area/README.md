# Day 15: Integrals and Area 📊

> **Phase 2: Calculus and Optimisation** · ⏱️ 45 to 60 minutes

## What you will learn

An integral adds up infinitely many thin slices: it is the **area under a curve**. In ML you meet integrals constantly: probabilities are areas under a density, expected values are integrals, and the famous **ROC AUC** score is literally an area computed with the trapezoid rule. Today you build four numerical integration methods, compare their accuracy, and compute an AUC from a model's ROC points.

## Concepts

| Method | Idea | Error with `n` slices |
|--------|------|-----------------------|
| Riemann (left, right, mid) | rectangles of width `h = (b − a) / n` | `~1/n` (mid: `~1/n²`) |
| Trapezoid | straight line between neighbours | `~1/n²` |
| Simpson | parabola through each 3 points, `n` must be even | `~1/n⁴` |
| Monte Carlo | `(b − a) · mean(f(random points))` | `~1/√n`, but works in any dimension |

| Application | Integral |
|-------------|----------|
| Probability | `P(a ≤ X ≤ b) = ∫ₐᵇ p(x) dx` |
| Expected value | `E[X] = ∫ x p(x) dx` |
| ROC AUC | area under the curve of true positive rate against false positive rate |

## Reading from your library 📚

* **EMAI**, Ch. 11 *Probability* (densities, expectations as integrals).
* **ESL**, Sec. 9.2.5 (ROC curves and the area under them).

## Your tasks (in `integration.py`)

1. `riemann(f, a, b, n, rule)`: `"left"`, `"right"` or `"mid"`
2. `trapezoid(f, a, b, n)`
3. `simpson(f, a, b, n)`: raise `ValueError` if `n` is odd
4. `monte_carlo(f, a, b, n, seed)`
5. `auc(fpr, tpr)`: trapezoid area over the given points (sort by `fpr` first; do not use `np.trapz`)
6. `probability_between(pdf, a, b)` and 7. `expected_value(pdf, a, b)` using your `simpson` with `n = 1000`

## How to check your work

```bash
cd "Day15 - Integrals and Area"
python -m pytest -v
python integration.py
```

<details>
<summary>💡 Hints</summary>

* `x = np.linspace(a, b, n + 1)` gives the slice edges; `f` works on arrays.
* Simpson weights: `1, 4, 2, 4, 2, ..., 4, 1`, then multiply the sum by `h / 3`.
* `auc`: `np.sum((x[1:] − x[:−1]) * (y[1:] + y[:−1]) / 2)`.

</details>

## Stretch goals ⭐

1. Make a log log plot of the error of each method against `n` for `∫₀^π sin x dx = 2`. Measure the slopes.
2. Estimate π with Monte Carlo: the area of a quarter circle `∫₀¹ √(1 − x²) dx = π / 4`.

## Self-check questions

* Why does Monte Carlo become the best method for a 100 dimensional integral?
* What AUC does a model that guesses randomly get, and why?
