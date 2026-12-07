# Day 17: Hessians and Convexity 🥣

> **Phase 2: Calculus and Optimisation** · ⏱️ 45 to 60 minutes

## What you will learn

The gradient says which way is downhill. The **Hessian** (the matrix of second derivatives) says how the ground **curves**: like a bowl (a minimum), a dome (a maximum) or a horse saddle. **Convex** losses are bowls everywhere, so gradient descent can never get stuck: that is why linear and logistic regression are easy to train, and why deep networks, full of saddles, are hard. Today you compute Hessians, classify critical points with eigenvalues, and run multidimensional Newton's method.

## Concepts

| Concept | Formula / test |
|---------|----------------|
| Hessian | `H[i, j] = ∂²f / ∂xᵢ ∂xⱼ` (symmetric) |
| Numerical entry | `(f(x + hᵢ + hⱼ) − f(x + hᵢ − hⱼ) − f(x − hᵢ + hⱼ) + f(x − hᵢ − hⱼ)) / 4h²` |
| Minimum | gradient 0 and all eigenvalues of `H` > 0 (positive definite) |
| Maximum | all eigenvalues < 0 |
| Saddle | some positive, some negative |
| Convex | `H` positive semidefinite (eigenvalues ≥ 0) everywhere |
| Newton step | `x ← x − H⁻¹ ∇f` (solve `H d = ∇f`, never invert) |

## Reading from your library 📚

* **EMAI**, Ch. 4 *Optimization for Neural Networks* (convexity, saddle points and the landscape of neural network losses).
* **ESL**, Sec. 4.4.1 (Newton's method for logistic regression uses exactly this Hessian step).

## Your tasks (in `convexity.py`)

1. `numerical_hessian(f, x, h)`
2. `eigen_signs(H)`: return `"positive definite"`, `"negative definite"`, `"indefinite"` or `"semidefinite"`
3. `classify_critical_point(f, x)`: `"minimum"`, `"maximum"`, `"saddle"` or `"inconclusive"`
4. `looks_convex(f, points)`: Hessian is positive semidefinite (eigenvalues ≥ −1e-6) at every sample point
5. `newton_method(grad, hess, x0, tol, max_iter)`: return `(x, steps)`
6. `logistic_loss_hessian(w, X)`: `Xᵀ diag(p(1 − p)) X / n` where `p = σ(X w)`

## How to check your work

```bash
cd "Day17 - Hessians and Convexity"
python -m pytest -v
python convexity.py
```

<details>
<summary>💡 Hints</summary>

* `np.linalg.eigvalsh` is the right function for symmetric matrices.
* `classify_critical_point`: first get the Hessian at `x`, then map the result of `eigen_signs`.
* `logistic_loss_hessian`: `(X * (p * (1 − p))[:, None]).T @ X / n` avoids building the diagonal matrix.

</details>

## Stretch goals ⭐

1. Plot the surface `f(x, y) = x² − y²` with `plot_surface` and see the saddle.
2. Show that the logistic loss Hessian is always positive semidefinite (hint: `vᵀ H v` is a sum of squares times positive numbers).

## Self-check questions

* Why can gradient descent slow down to almost nothing near a saddle point?
* Why is convexity such good news for a model like logistic regression?
