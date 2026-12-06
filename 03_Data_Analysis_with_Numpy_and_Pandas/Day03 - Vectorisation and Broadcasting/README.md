# Day 03: Vectorisation and Broadcasting 📡

> **Phase 1: NumPy** · ⏱️ 45 minutes

## What you will learn

Write maths on **whole arrays at once** instead of looping (vectorisation), and let NumPy stretch arrays of different shapes to fit each other (broadcasting). This is how every ML library computes on millions of numbers. Today's rule: **no `for` or `while` loops** (a test checks!).

## Concepts

| Concept | Example |
|---------|---------|
| Element-wise maths | `prices * 1.1`, `a + b`, `a ** 2`, `np.sqrt(a)` |
| Universal functions (ufuncs) | `np.exp`, `np.log`, `np.round`, `np.abs`, `np.maximum` |
| Broadcasting rule | compare shapes from the right: sizes must be equal or 1 |
| Add an axis | `a[:, np.newaxis]` turns shape `(4,)` into `(4, 1)` |
| Keep dims when reducing | `m.sum(axis=1, keepdims=True)` keeps shape `(n, 1)` so it broadcasts back |
| Safe division | `np.divide(a, b, out=np.zeros_like(a), where=b != 0)` |

### Broadcasting picture

```
prices[:, None]   shape (4, 1)        multipliers[None, :]   shape (1, 3)
   290,000                                0.8  1.0  1.25
 1,290,000        *                       →  result shape (4, 3)
   ...
```

## Your tasks (in `broadcasting.py`)

1. `vnd_to_usd(prices_vnd, rate=25_000)`, 2 decimals.
2. `apply_discounts(prices, discounts)`.
3. `price_table(prices, multipliers)`: an outer product with broadcasting.
4. `row_shares(m)`: each row divided by its total.
5. `centre_columns(m)`: subtract column means (a key step of standardising features).
6. `distance_matrix(points)`: all pairwise distances, the core of k-nearest neighbours and clustering.
7. `savings_growth(principal, yearly_rate, years)`.
8. `safe_divide(a, b)`: `0` where `b == 0`, with no warnings.

## How to check your work

```bash
cd "Day03 - Vectorisation and Broadcasting"
python -m pytest -v
```

<details>
<summary>💡 Hints</summary>

* For `distance_matrix`, `points[:, None, :] - points[None, :, :]` has shape `(n, n, 2)`.
* `centre_columns`: `m.mean(axis=0)` has shape `(cols,)`, which broadcasts against `(rows, cols)` automatically.

</details>

## Stretch goals ⭐

1. Standardise columns: `(m - mean) / std` (z-scores).
2. Use `distance_matrix` to find each point's nearest neighbour (`np.argsort` on each row, skipping itself).

## Self-check questions

* Can shapes `(3, 4)` and `(4,)` broadcast? `(3, 4)` and `(3,)`? Why?
* Why is a vectorised version faster than a Python loop doing the same work?
