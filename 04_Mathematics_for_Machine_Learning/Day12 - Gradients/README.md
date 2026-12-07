# Day 12: Gradients ⛰️

> **Phase 2: Calculus and Optimisation** · ⏱️ 45 to 60 minutes

## What you will learn

A model has thousands or billions of weights, so we need the derivative with respect to **each** of them: that vector of partial derivatives is the **gradient** `∇f`. It points uphill, in the direction of steepest increase. Today you compute gradients numerically and analytically, verify one against the other with a **gradient check** (exactly what PyTorch developers do when writing new layers), and explore the slopes of a mountain near Tây Ninh.

## Concepts

| Concept | Formula |
|---------|---------|
| Partial derivative | change one input, keep the others fixed |
| Gradient | `∇f(x) = [∂f/∂x₁, ..., ∂f/∂xₙ]` |
| Directional derivative | `∇f · u` with `u` a unit vector |
| Steepest ascent | direction `∇f / ‖∇f‖` |
| Quadratic `f = ½ xᵀ A x − bᵀ x` (A symmetric) | `∇f = A x − b` |
| MSE of a linear model `‖X w − y‖² / n` | `∇ = 2 Xᵀ (X w − y) / n` |
| Gradient check | `‖g_a − g_n‖ / max(‖g_a‖ + ‖g_n‖, 1e-12)`; below `1e-6` means your formula is right |
| Jacobian | for `F: ℝⁿ → ℝᵐ`, the `m × n` matrix of all partial derivatives |

## Reading from your library 📚

* **EMAI**, Ch. 4 *Optimization for Neural Networks* (gradients of loss functions).
* **ESL**, Sec. 11.4 *Fitting Neural Networks* (gradients of the squared error loss).

## Your tasks (in `gradients.py`)

1. `numerical_gradient(f, x, h)` with central differences
2. `gradient_check(g_analytic, g_numeric)`
3. `quadratic_gradient(A, b, x)`  4. `mse_gradient(w, X, y)`
5. `directional_derivative(f, x, direction)`
6. `steepest_ascent(f, x)`
7. `numerical_jacobian(F, x)`

## How to check your work

```bash
cd "Day12 - Gradients"
python -m pytest -v
python gradients.py
```

<details>
<summary>💡 Hints</summary>

* Loop over coordinates: `e = np.zeros_like(x); e[i] = h`, then `(f(x + e) − f(x − e)) / (2h)`.
* Jacobian: column `j` is `(F(x + e_j) − F(x − e_j)) / 2h`.

</details>

## Stretch goals ⭐

1. Draw the mountain with `plt.contour` and arrows of `−∇f` (`plt.quiver`). Where would water flow?
2. Time `numerical_gradient` for 1 000 weights. Why does deep learning compute gradients analytically (Day 13 and 18) instead?

## Self-check questions

* Why is the gradient perpendicular to the contour lines?
* If a gradient check gives `1e-2`, what would you suspect?
