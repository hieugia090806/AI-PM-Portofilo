# Day 28: Logistic Regression and Optimisers 🎓

> **Phase 4: Machine Learning from Scratch** · ⏱️ 60 minutes

## What you will learn

**Logistic regression** is the bridge between statistics and neural networks: a linear score squashed by a sigmoid, trained by minimising cross entropy (Day 23 showed this is maximum likelihood). Today you build it from scratch to predict whether a student passes a unit, and you implement the three optimisers that dominate deep learning: plain **gradient descent**, **momentum** and **Adam**. With unscaled features (hours from 0 to 40, attendance from 40 to 100), you will see why Adam became the default choice.

## Concepts

| Concept | Formula |
|---------|---------|
| Probability | `p = σ(X_b w)` |
| Log loss | `−mean[y log p + (1 − y) log(1 − p)]` |
| Gradient | `X_bᵀ (p − y) / n` (the `σ'` cancels, as you found on Day 13) |
| Gradient descent | `w ← w − lr · g` |
| Momentum | `v ← β v + g`, `w ← w − lr · v` |
| Adam | `m ← β₁ m + (1 − β₁) g`, `v ← β₂ v + (1 − β₂) g²`, `m̂ = m / (1 − β₁ᵗ)`, `v̂ = v / (1 − β₂ᵗ)`, `w ← w − lr · m̂ / (√v̂ + ε)` |

Adam gives every weight its own step size (divided by `√v̂`), so badly scaled features stop being a problem.

## Reading from your library 📚

* **ESL**, Sec. 4.4 *Logistic Regression* (the model, the log likelihood 4.20 and its gradient 4.21).
* **EMAI**, Ch. 4 *Optimization for Neural Networks* (momentum, adaptive learning rates and Adam).

## Your tasks (in `logreg.py`)

1. `sigmoid(z)`: stable for very negative `z` too
2. `predict_proba(w, Xb)`
3. `log_loss(w, Xb, y)` (clip probabilities at `1e-12`)  4. `log_loss_gradient(w, Xb, y)`
5. `GD.step`, `Momentum.step`, `Adam.step`: each returns the new weights and keeps its own state
6. `train(Xb, y, optimizer, epochs)`: from zeros; return `(w, losses)` with the loss before each step
7. `accuracy(w, Xb, y)`

## How to check your work

```bash
cd "Day28 - Logistic Regression and Optimisers"
python -m pytest -v
python logreg.py
```

<details>
<summary>💡 Hints</summary>

* Stable sigmoid: let `e = np.exp(−np.abs(z))` (it can never overflow), then `np.where(z >= 0, 1 / (1 + e), e / (1 + e))`. Check that both branches equal `σ(z)`.
* In the optimisers, create the state lazily on the first call: `if self.v is None: self.v = np.zeros_like(w)`.
* Adam's `t` starts at 0 and is increased **before** the bias correction.

</details>

## Stretch goals ⭐

1. Plot the three loss curves on one chart (log scale on the y axis).
2. Standardise the features (Day 27) and rerun plain gradient descent. How much does the gap to Adam shrink?

## Self-check questions

* Why does momentum help in a long narrow valley (remember Rosenbrock on Day 14)?
* What does the weight on study hours mean in terms of **odds** of passing?
