# Day 09: SVD and Image Compression 🖼️

> **Phase 1: Linear Algebra** · ⏱️ 45 to 60 minutes

## What you will learn

The **Singular Value Decomposition** writes any matrix as a sum of simple rank one pieces, ordered from most to least important: `A = Σ σᵢ uᵢ vᵢᵀ`. Keeping only the first `k` pieces gives the **best possible** rank `k` approximation (Eckart Young theorem). This one idea powers image compression, recommender systems (Netflix prize), latent semantic analysis and LoRA fine tuning of LLMs. Today you compress a grayscale image.

## Concepts

| Concept | Formula |
|---------|---------|
| SVD | `U, s, Vt = np.linalg.svd(A, full_matrices=False)`, singular values `s` sorted largest first |
| Rank k approximation | `A_k = U[:, :k] @ np.diag(s[:k]) @ Vt[:k]` |
| Energy kept | `Σ_{i<k} σᵢ² / Σ σᵢ²` |
| Eckart Young | `‖A − A_k‖_F² = Σ_{i≥k} σᵢ²` (the error is exactly the dropped energy) |
| Storage | `k (m + n + 1)` numbers instead of `m n` |

## Reading from your library 📚

* **EMAI**, Ch. 6 *Singular Value Decomposition: Image Processing, Natural Language Processing, and Social Media*.
* **ESL**, Sec. 14.5.1 (the SVD as the engine behind principal components).

## Your tasks (in `svd.py`)

1. `low_rank(A, k)`
2. `energy_kept(s, k)`
3. `rank_for_energy(s, target)`: smallest `k` keeping at least `target` of the energy
4. `compression_ratio(shape, k)`: stored numbers divided by `m n`
5. `relative_error(A, A_k)`: `‖A − A_k‖_F / ‖A‖_F`
6. `compress(image, target)`: choose `k` for the target energy and return `(A_k, k)`

## How to check your work

```bash
cd "Day09 - SVD and Image Compression"
python -m pytest -v
python svd.py
```

<details>
<summary>💡 Hints</summary>

* `np.cumsum(s ** 2) / np.sum(s ** 2)` gives the energy for every `k` at once; `np.searchsorted(..., target) + 1` finds the smallest `k`. Watch out for rounding right at the target: compare with a tiny tolerance.
* `np.linalg.norm(M)` of a matrix is the Frobenius norm by default.

</details>

## Stretch goals ⭐

1. Load a real photo with `matplotlib.pyplot.imread`, convert it to grayscale and compress it with `k = 5, 20, 50`. Show the results side by side.
2. Compress each colour channel separately for a colour image.

## Self-check questions

* Why does a picture with a simple background compress better than random noise?
* For a 1000 × 1000 image, above which `k` does SVD storage stop saving space?
