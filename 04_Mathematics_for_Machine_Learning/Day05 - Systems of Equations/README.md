# Day 05: Systems of Equations ☕

> **Phase 1: Linear Algebra** · ⏱️ 45 to 60 minutes

## What you will learn

`np.linalg.solve` hides a classic algorithm: **Gaussian elimination**. Today you write it yourself, learn to tell whether a system has one, many or no solutions (using **rank**), and see why some systems are dangerous to solve on a computer (**condition number**). The application is a coffee shop that must blend three bean types to hit a target weight, cost and caffeine level.

## Concepts

| Concept | Meaning |
|---------|---------|
| `A x = b` | each row is one equation, each column one unknown |
| Gaussian elimination | turn `A` into an upper triangular matrix with row operations, then back substitute |
| Partial pivoting | before eliminating column `j`, swap in the row with the largest `|A[i, j]|` (avoids dividing by tiny numbers) |
| Rank | number of independent equations (`np.linalg.matrix_rank`) |
| Unique / infinite / none | `rank(A) = rank([A | b]) = n` / `rank(A) = rank([A | b]) < n` / `rank(A) < rank([A | b])` |
| Residual | `‖A x − b‖`: how well a solution satisfies the equations |
| Condition number | `np.linalg.cond(A)`: about how many digits of accuracy you lose is `log10(cond)` |

## Reading from your library 📚

* **EMAI**, Ch. 3 *Fitting Functions to Data* (linear systems are the starting point for fitting).
* **PDA**, Ch. 4, section *Linear Algebra* (the `numpy.linalg` toolbox).

## Your tasks (in `systems.py`)

1. `gaussian_elimination(A, b)`: partial pivoting plus back substitution; raise `ValueError` if a pivot is (almost) zero. No `np.linalg` allowed here.
2. `classify_system(A, b)`: `"unique"`, `"infinite"` or `"none"`
3. `residual_norm(A, x, b)`
4. `blend_amounts(prices, caffeine, total_kg, total_cost, total_caffeine)`
5. `hilbert(n)`: the famously ill conditioned matrix `H[i, j] = 1 / (i + j + 1)`
6. `digits_lost(A)`: `log10` of the condition number

## How to check your work

```bash
cd "Day05 - Systems of Equations"
python -m pytest -v
python systems.py
```

<details>
<summary>💡 Hints</summary>

* Work on copies: `A = A.astype(float).copy()`. Swap rows with `A[[j, p]] = A[[p, j]]` (do the same to `b`).
* Back substitution from the last row up: `x[i] = (b[i] − A[i, i+1:] @ x[i+1:]) / A[i, i]`.
* The blend: three unknowns (kg of each bean) and three equations (total weight, total cost, total caffeine).

</details>

## Stretch goals ⭐

1. Solve `hilbert(12) @ x = hilbert(12) @ ones` and look at how far `x` is from all ones.
2. Count the operations of your elimination and confirm it grows like `n³`.

## Self-check questions

* Why does a negative answer in the blend problem mean the target is impossible in practice even though the maths has a solution?
* What does rank tell you about duplicated features in a dataset?
