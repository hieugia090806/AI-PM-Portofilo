# Day 26: Loss Functions 📉

> **Phase 4: Machine Learning from Scratch** · ⏱️ 45 to 60 minutes

## What you will learn

The loss function is how you tell a model what "good" means, and different losses lead to different answers. Squared error chases outliers, absolute error ignores them, and **Huber** sits in between. For classification, **softmax** turns raw scores into probabilities and **cross entropy** punishes confident mistakes. Today you implement them with their gradients, see which constant each loss prefers on house prices with an outlier, and code the numerically **stable softmax** that every deep learning library uses.

## Concepts

| Loss | Formula | Best constant prediction |
|------|---------|--------------------------|
| MSE | `mean((ŷ − y)²)` | the **mean** |
| MAE | `mean(|ŷ − y|)` | the **median** |
| Huber(`δ`) | `½ r²` if `|r| ≤ δ`, else `δ (|r| − ½ δ)` with `r = ŷ − y` | in between |

| Classification piece | Formula |
|----------------------|---------|
| Softmax | `pᵢ = e^(zᵢ − max z) / Σⱼ e^(zⱼ − max z)` (subtracting the max avoids overflow and changes nothing) |
| Cross entropy | `−mean(log p[correct class])` |
| Gradient of softmax + cross entropy w.r.t. scores | `(P − Y_onehot) / n`, beautifully simple |

## Reading from your library 📚

* **ESL**, Sec. 10.6 *Loss Functions and Robustness* (squared error, absolute error and Huber loss).
* **EMAI**, Ch. 3 *Fitting Functions to Data* (loss functions) and Ch. 5 (softmax and cross entropy for classification).

## Your tasks (in `losses.py`)

1. `mse(y, y_hat)`, `mae(y, y_hat)`, `huber(y, y_hat, delta)`
2. `mse_gradient(y, y_hat)`: derivative with respect to each prediction
3. `best_constant(y, loss, grid)`: the grid value that minimises `loss(y, constant)`
4. `one_hot(labels, n_classes)`
5. `softmax(Z)`: row wise and stable
6. `cross_entropy(labels, P)`: clip `P` at `1e-12`
7. `softmax_cross_entropy_gradient(Z, labels)`

## How to check your work

```bash
cd "Day26 - Loss Functions"
python -m pytest -v
python losses.py
```

<details>
<summary>💡 Hints</summary>

* `huber`: `r = np.abs(y_hat − y)`, then `np.where(r <= delta, 0.5 * r ** 2, delta * (r − 0.5 * delta)).mean()`.
* Stable softmax: `Z − Z.max(axis=1, keepdims=True)` before `np.exp`.
* `best_constant`: pass `np.full_like(y, c)` as the prediction for every `c` in the grid.

</details>

## Stretch goals ⭐

1. Plot the three regression losses as functions of the residual `r` on one chart.
2. Check `softmax_cross_entropy_gradient` against your Day 12 `numerical_gradient`.

## Self-check questions

* Why does `softmax([1000, 1001])` crash with the naive formula but not with the stable one?
* A model predicts the correct class with probability 0.01. How large is its cross entropy, and why is that a strong signal?
