# Day 06: Linear Algebra 📐

> **Phase 1: NumPy** · ⏱️ 45 to 60 minutes

## What you will learn

Machine learning is mostly linear algebra. Today you train your first model **from scratch**: a linear regression that predicts delivery time (minutes) from distance (km) and number of items. Then you compute **cosine similarity**, the maths behind recommendations and the vector search of LLM apps (like the pgvector vs Milvus topic of your INF10025 paper).

## Concepts

| Concept | Example |
|---------|---------|
| Matrix product | `A @ B` (or `np.dot`) |
| Transpose | `A.T` |
| Solve `A x = b` | `np.linalg.solve(A, b)`: faster and more accurate than `np.linalg.inv(A) @ b` |
| Vector length | `np.linalg.norm(v)`, per row: `np.linalg.norm(M, axis=1, keepdims=True)` |
| Linear model | `y ≈ X_b @ w` where `X_b` has a leading column of ones (the intercept) |
| Normal equation | `(Xᵀ X) w = Xᵀ y` |
| Cosine similarity | `(a · b) / (‖a‖ ‖b‖)`: 1 = same direction, 0 = unrelated |

```
minutes ≈ w0 + w1 · distance + w2 · items
          ↑ intercept (bias)
```

## Your tasks (in `linear_algebra.py`)

1. `add_bias(X)`: add the column of ones.
2. `fit_linear_regression(X, y)`: the normal equation with `np.linalg.solve` (a test forbids `inv`).
3. `predict(X, w)`.
4. `mse(y_true, y_pred)` and 5. `r2_score(y_true, y_pred)`.
6. `solve_bundle_prices(bundles, totals)`: find product prices from bundle prices (a square system).
7. `cosine_similarity_matrix(M)`: all pairwise similarities in one matrix product.
8. `most_similar(M, i)`: the nearest neighbour of row `i`.

## How to check your work

```bash
cd "Day06 - Linear Algebra"
python -m pytest -v
python linear_algebra.py
```

<details>
<summary>💡 Hints</summary>

* Shapes: `Xb` is `(n, 3)`, `Xb.T @ Xb` is `(3, 3)`, `Xb.T @ y` is `(3,)`.
* `most_similar`: set the diagonal entry to `-np.inf` on a **copy** before `argmax`.

</details>

## Stretch goals ⭐

1. Fit the same data with `np.linalg.lstsq` and compare the weights.
2. Train the model with **gradient descent** instead: start with `w = 0` and repeat `w -= lr * 2/n * Xb.T @ (Xb @ w - y)`. How many steps until it matches?

## Self-check questions

* What does each weight mean in plain words ("each extra km adds about ... minutes")?
* Why is `solve` preferred to computing an inverse matrix?
