# Day 08: Orthogonality and QR 🧭

> **Phase 1: Linear Algebra** · ⏱️ 45 to 60 minutes

## What you will learn

Orthogonal (perpendicular) vectors do not share information, which makes them the cleanest possible features. Today you implement **projection** and the **Gram Schmidt** process, build a **QR decomposition** from it, and use QR to solve least squares more safely than the normal equation. The application is a real research idea: **removing a bias direction** (for example a gender direction) from word embeddings.

## Concepts

| Concept | Formula |
|---------|---------|
| Projection of `u` onto `v` | `proj_v(u) = (u · v / v · v) v` |
| Remove a direction | `u − proj_v(u)` is orthogonal to `v` |
| Orthonormal columns | `Qᵀ Q = I` |
| Gram Schmidt | for each column, subtract its projections onto the earlier `q`s, then normalise |
| QR decomposition | `A = Q R`, `Q` orthonormal columns, `R = Qᵀ A` upper triangular |
| Least squares by QR | solve `R x = Qᵀ b` (no `Aᵀ A`, so no squared condition number) |

## Reading from your library 📚

* **ESL**, Sec. 3.2.3 *Multiple Regression from Simple Univariate Regression* (Gram Schmidt and the QR view of regression, Algorithm 3.1).
* **EMAI**, Ch. 7 (word vectors, the setting for the debiasing task).

## Your tasks (in `orthogonal.py`)

1. `project_onto(u, v)`  2. `remove_direction(u, v)`
3. `gram_schmidt(A)`: raise `ValueError` if a column is (almost) dependent on earlier ones
4. `is_orthonormal(Q)`
5. `qr_decompose(A)` built on your `gram_schmidt` (not `np.linalg.qr`)
6. `least_squares_qr(A, b)`
7. `debias(embeddings, words, pair)`: remove the direction `word_a − word_b` from every embedding

## How to check your work

```bash
cd "Day08 - Orthogonality and QR"
python -m pytest -v
python orthogonal.py
```

<details>
<summary>💡 Hints</summary>

* In Gram Schmidt subtract projections from the **current, partly cleaned** vector (the "modified" version); it is more stable.
* `R = Q.T @ A` and then `np.triu(R)` removes rounding noise below the diagonal.

</details>

## Stretch goals ⭐

1. Compare `least_squares_qr` with the normal equation on `np.vander(x, 16)` from Day 06. Which is more accurate?
2. Read about the paper *Man is to Computer Programmer as Woman is to Homemaker?* (Bolukbasi et al., 2016) that introduced this debiasing idea.

## Self-check questions

* Why does `Qᵀ Q = I` make `Q` easy to "invert"?
* After debiasing, can the model still tell "king" from "queen"? Should it?
