# Day 06: Least Squares 📈

> **Phase 1: Linear Algebra** · ⏱️ 45 to 60 minutes

## What you will learn

Real data never fits a line exactly, so `A x = b` has **no** solution when there are more equations (data points) than unknowns. **Least squares** finds the `x` that makes the error `‖A x − b‖²` as small as possible. Geometrically, it **projects** `b` onto the space spanned by the columns of `A`. This is linear regression, and it is the first model in every ML course.

Today you predict apartment prices in Thu Duc from size and distance to the city centre, then fit polynomial curves to a day of temperature readings.

## Concepts

| Concept | Formula |
|---------|---------|
| Normal equation | `(Aᵀ A) x = Aᵀ b` |
| Polynomial features | `[1, x, x², ..., xᵈ]` turns curve fitting into a linear problem |
| `np.linalg.lstsq(A, b, rcond=None)[0]` | numerically safer least squares (uses SVD) |
| Projection matrix | `P = A (Aᵀ A)⁻¹ Aᵀ`; `P b` is the closest point to `b` in the column space |
| Residual is orthogonal | `Aᵀ (b − A x̂) = 0`: the error is at a right angle to every feature |
| RMSE | `sqrt(mean((y − ŷ)²))`, in the same units as `y` |

## Reading from your library 📚

* **ESL**, Sec. 3.2 *Linear Regression Models and Least Squares* (including the geometric picture of projection, Fig. 3.2).
* **EMAI**, Ch. 3 *Fitting Functions to Data*.

## Your tasks (in `least_squares.py`)

1. `design_matrix(X)`  2. `normal_equation(X, y)`
3. `polynomial_features(x, degree)`  4. `fit_polynomial(x, y, degree)` with `lstsq`
5. `predict_polynomial(coefs, x)`  6. `rmse(y, y_hat)`
7. `projection_matrix(A)` without computing an inverse

## How to check your work

```bash
cd "Day06 - Least Squares"
python -m pytest -v
python least_squares.py
```

<details>
<summary>💡 Hints</summary>

* `np.vander(x, degree + 1, increasing=True)` builds polynomial features in one call (or use `x[:, None] ** np.arange(degree + 1)`).
* `projection_matrix`: `A @ np.linalg.solve(A.T @ A, A.T)`.

</details>

## Stretch goals ⭐

1. Fit degrees 1 to 10 to the temperature data and plot the curves. Which degree starts to wiggle (overfit)?
2. Compare `normal_equation` and `lstsq` on `polynomial_features(x, 15)`. Which one breaks first, and why (think Day 05)?

## Self-check questions

* Why is a projected point the *closest* point in the column space?
* What does the residual being orthogonal to every column mean in words?
