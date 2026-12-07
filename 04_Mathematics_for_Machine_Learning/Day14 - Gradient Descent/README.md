# Day 14: Gradient Descent 🚚

> **Phase 2: Calculus and Optimisation** · ⏱️ 45 to 60 minutes

## What you will learn

The gradient points uphill, so to **minimise** a loss you step the other way: `x ← x − lr · ∇f(x)`. That single line trains almost every model in deep learning. Today you implement it with a history of every step, see how the **learning rate** decides between crawling, converging and exploding, try it on the famous banana shaped **Rosenbrock** function, and use it to place a delivery hub that serves five districts of Ho Chi Minh City.

## Concepts

| Concept | Formula / meaning |
|---------|-------------------|
| Update | `x ← x − lr · ∇f(x)` |
| Stop early | when `‖∇f(x)‖ < tol` |
| Too small `lr` | very slow |
| Too large `lr` | oscillates or **diverges** (values blow up) |
| Rosenbrock | `f(x, y) = (1 − x)² + 100 (y − x²)²`, minimum at `(1, 1)` inside a narrow curved valley |
| Hub cost | `Σ wᵢ ‖h − pᵢ‖²` (orders `wᵢ` from district `i` at point `pᵢ`) |
| Hub gradient | `2 Σ wᵢ (h − pᵢ)`; the exact answer is the weighted mean of the points |

## Reading from your library 📚

* **EMAI**, Ch. 4 *Optimization for Neural Networks* (gradient descent and the role of the learning rate).
* **ESL**, Sec. 11.4 (gradient descent as used to fit neural networks, with the learning rate γ).

## Your tasks (in `gradient_descent.py`)

1. `gradient_descent(grad, x0, lr, steps, tol)`: return `(x, history)`; `history` holds `x0` and every point after it
2. `has_diverged(history)`: any `nan`/`inf`, or a final norm above `1e6`
3. `best_learning_rate(f, grad, x0, lrs, steps)`: the `lr` giving the lowest final `f` (diverged runs count as `inf`)
4. `rosenbrock(p)` and 5. `rosenbrock_grad(p)`
6. `hub_cost(h, points, weights)` and 7. `hub_grad(h, points, weights)`
8. `best_hub(points, weights, lr, steps)` with your gradient descent

## How to check your work

```bash
cd "Day14 - Gradient Descent"
python -m pytest -v
python gradient_descent.py
```

<details>
<summary>💡 Hints</summary>

* Rosenbrock gradient: `∂f/∂x = −2(1 − x) − 400 x (y − x²)`, `∂f/∂y = 200 (y − x²)`.
* Use `with np.errstate(over="ignore", invalid="ignore"):` around a run that might explode, so NumPy does not spam warnings.

</details>

## Stretch goals ⭐

1. Plot the Rosenbrock contours and the path from `(−1.5, 2)`. Why does it zigzag?
2. Add a decaying learning rate `lr_t = lr / (1 + 0.01 t)`. Does it help?

## Self-check questions

* Why does a hub with a very large weight (lots of orders) pull the answer towards it?
* For `f(x) = x²` and `lr = 1.0`, what happens and why?
