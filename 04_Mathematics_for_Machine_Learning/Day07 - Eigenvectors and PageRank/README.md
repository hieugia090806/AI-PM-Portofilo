# Day 07: Eigenvectors and PageRank 🌐

> **Phase 1: Linear Algebra** · ⏱️ 45 to 60 minutes

## What you will learn

An **eigenvector** of `A` is a direction that `A` only stretches: `A v = λ v`. Eigenvectors are everywhere in ML: PCA (Day 10), the stability of training, spectral clustering and graph neural networks. Today you compute the dominant eigenvector with **power iteration** and use it to rebuild Google's original **PageRank** on a small university website.

## Concepts

| Concept | Formula |
|---------|---------|
| Eigenpair | `A v = λ v`, with `v ≠ 0` |
| Power iteration | repeat `v ← A v / ‖A v‖`; converges to the eigenvector with the largest `|λ|` |
| Rayleigh quotient | `λ ≈ (vᵀ A v) / (vᵀ v)` |
| Link matrix | `M[j, i] = 1 / outdegree(i)` if page `i` links to `j`; a page with no links spreads evenly (`1 / n`) |
| Google matrix | `G = d M + (1 − d) / n`, damping `d = 0.85` (a surfer sometimes jumps to a random page) |
| PageRank | the eigenvector of `G` for eigenvalue 1, scaled to sum to 1 |

## Reading from your library 📚

* **EMAI**, Ch. 9 *Graph Models* (PageRank and random walks on graphs).
* 3Blue1Brown, *Essence of Linear Algebra*, episode 14 (eigenvectors and eigenvalues).

## Your tasks (in `eigen.py`)

1. `power_iteration(A, iters, tol)`: return `(eigenvalue, unit eigenvector)`, sign fixed so the largest entry is positive
2. `rayleigh_quotient(A, v)`
3. `is_eigenpair(A, lam, v)`
4. `link_matrix(links, n)`
5. `pagerank(links, n, damping, tol)` by power iteration
6. `ranking(scores, names)`: names from most to least important

## How to check your work

```bash
cd "Day07 - Eigenvectors and PageRank"
python -m pytest -v
python eigen.py
```

<details>
<summary>💡 Hints</summary>

* Fix the sign with `if v[np.argmax(np.abs(v))] < 0: v = -v`.
* PageRank: start from `r = np.full(n, 1 / n)` and repeat `r = G @ r` until `np.abs(new - r).sum() < tol`.

</details>

## Stretch goals ⭐

1. Check your PageRank against `np.linalg.eig(G)`.
2. Add a "link farm" of 5 pages that all link to one page. How much does that page's rank rise? Why does damping limit the damage?

## Self-check questions

* Why does power iteration find the *largest* eigenvalue and not another one?
* What would happen to PageRank without damping if some pages only link to each other?
