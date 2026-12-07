# Day 10: PCA Milestone 🏁

> **Phase 1: Linear Algebra (milestone)** · ⏱️ 60 to 90 minutes

## What you will learn

**Principal Component Analysis** combines everything from Days 01 to 09: centring (vectors), the covariance matrix (matrix products), eigenvectors (Day 07), orthogonality (Day 08) and the SVD view (Day 09). PCA finds the directions in which the data varies most, so you can describe 6 features with 2 numbers, plot high dimensional data, remove noise or speed up a model.

The dataset: 200 laptops with 6 specs (CPU score, RAM, GPU score, weight, battery hours, price). Underneath, they are driven by only two hidden factors: *performance* and *portability*. Can PCA discover that?

## Concepts

| Step | Formula |
|------|---------|
| Standardise | `z = (x − mean) / std`, so kilograms and millions of dong are comparable |
| Covariance | `C = Xcᵀ Xc / (n − 1)` with `Xc` the centred data |
| Components | eigenvectors of `C` sorted by eigenvalue, largest first (`np.linalg.eigh`) |
| Explained variance ratio | `λᵢ / Σ λ` |
| Project | `Z = (X − mean) @ Wᵀ` (`W` holds the top `k` components as rows) |
| Reconstruct | `X̂ = Z @ W + mean` |

## Reading from your library 📚

* **ESL**, Sec. 14.5.1 *Principal Components*.
* **EMAI**, Ch. 6 (the PCA section, linking PCA to the SVD you used yesterday).

## Your tasks (in `pca.py`)

1. `standardize(X)`: return `(Z, mean, std)`
2. `covariance_matrix(X)`: implement the formula (a test compares with `np.cov`)
3. The `PCA` class: `fit`, `transform`, `inverse_transform`. After `fit` it must have `mean_`, `components_` (shape `(k, d)`, each row with its largest entry positive), `explained_variance_` and `explained_variance_ratio_`
4. `components_for(X, target)`: smallest `k` explaining at least `target` of the variance
5. `reconstruction_error(X, k)`: mean squared error after a round trip through `k` components

## How to check your work

```bash
cd "Day10 - PCA Milestone"
python -m pytest -v
python pca.py
```

<details>
<summary>💡 Hints</summary>

* `np.linalg.eigh` returns eigenvalues in **ascending** order; reverse with `[::-1]`.
* Keep the **full** variance total from all eigenvalues when computing ratios, even if you keep only `k` components.

</details>

## Stretch goals ⭐

1. Scatter plot the 2D projection coloured by price. Do "gaming" and "ultrabook" laptops separate?
2. Implement `fit` again using `np.linalg.svd` of the centred data and check the components match (up to sign).

## Self-check questions

* Look at `components_[0]`: which specs move together? Give the component a human name.
* Why must you standardise before PCA when features have different units?
