# Day 27: Linear Regression with Gradient Descent 🚕

> **Phase 4: Machine Learning from Scratch** · ⏱️ 60 minutes

## What you will learn

On Day 06 you solved linear regression in one shot with the normal equation. That stops working when you have millions of rows or features that do not fit in memory, so real systems train with **gradient descent** instead, usually on small random **mini batches**. Today you train a ride fare model both ways, learn why **standardising** features makes gradient descent dramatically faster, and add **ridge regularisation** (an L2 penalty that keeps weights small and models stable).

## Concepts

| Concept | Formula |
|---------|---------|
| Model | `ŷ = X_b w` (`X_b` has a leading column of ones) |
| Loss | `MSE = mean((X_b w − y)²)` |
| Gradient | `2 X_bᵀ (X_b w − y) / n` (Day 12) |
| Standardise | fit `mean`, `std` on the **training** set only, then apply the same numbers to test data |
| Mini batch SGD | shuffle each epoch, then update on chunks of `batch_size` rows |
| Ridge (closed form) | `w = (X_bᵀ X_b + λ D)⁻¹ X_bᵀ y` with `D = diag(0, 1, ..., 1)` (the intercept is not penalised) |
| Train/test split | hold out data the model never sees, to measure honest error |

## Reading from your library 📚

* **ESL**, Sec. 3.4.1 *Ridge Regression* (equation 3.44 and why we do not penalise the intercept).
* **EMAI**, Ch. 4 *Optimization for Neural Networks* (stochastic gradient descent and mini batches).

## Your tasks (in `linreg_gd.py`)

1. `train_test_split(X, y, test_ratio, seed)`
2. `fit_standardizer(X)` and 3. `apply_standardizer(X, mean, std)`
4. `batch_gd(X, y, lr, epochs)`: return `(w, losses)` with one loss per epoch (measured **before** the update)
5. `minibatch_sgd(X, y, lr, epochs, batch_size, seed)`: return `(w, losses)` with the full data loss after each epoch
6. `ridge_closed_form(X, y, lam)`

## How to check your work

```bash
cd "Day27 - Linear Regression with Gradient Descent"
python -m pytest -v
python linreg_gd.py
```

<details>
<summary>💡 Hints</summary>

* Split: `idx = np.random.default_rng(seed).permutation(len(X))`; the first `round(test_ratio * n)` indices are the test set.
* In `minibatch_sgd` create `rng` once, then `order = rng.permutation(n)` at the start of every epoch.

</details>

## Stretch goals ⭐

1. Run `batch_gd` on the **raw** (not standardised) features. What is the largest learning rate that does not diverge, and how many epochs does it need?
2. Plot training loss curves for `batch_size = 1, 16, 400`. Which is noisiest, and which is fastest per epoch?

## Self-check questions

* Why must the test set be standardised with the training mean and std, not its own?
* What happens to the ridge weights as `λ` grows very large?
