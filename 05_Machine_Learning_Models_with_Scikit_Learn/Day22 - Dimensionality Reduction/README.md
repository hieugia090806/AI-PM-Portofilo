# Day 22: Dimensionality Reduction ✍️

> **Phase 4: Unsupervised Learning** · ⏱️ 45 to 60 minutes

## What you will learn

You wrote PCA from scratch in maths Day 10. Today you use scikit-learn's `PCA` on 1,797 handwritten digits (8 × 8 pixels = 64 features), confirm it matches your NumPy eigen decomposition, find how many components keep 95% of the variance, compress and rebuild digits, and put PCA **inside a pipeline** to see the accuracy versus speed trade off of a classifier trained on fewer features. t SNE, a non linear method for 2D pictures of high dimensional data, is your stretch goal.

## Concepts

| Concept | Code |
|---------|------|
| Fit PCA | `PCA(n_components=k).fit(X)` |
| Keep a share of variance | `PCA(n_components=0.95)` picks `k` automatically (`n_components_`) |
| Variance per component | `explained_variance_ratio_` |
| Compress and rebuild | `inverse_transform(transform(X))` |
| PCA as a preprocessing step | `make_pipeline(StandardScaler(), PCA(k), LogisticRegression())` |
| t SNE | `TSNE(n_components=2)`: great pictures, **not** a preprocessing step (no `transform` for new data) |

## Reading from your library 📚

* **HOML**, Ch. 8 *Dimensionality Reduction* (the curse of dimensionality, PCA, choosing the right number of dimensions, PCA for compression, other techniques such as t SNE).
* **MML**, Ch. 10 *Dimensionality Reduction with Principal Component Analysis*.
* **IMLP**, Ch. 3, section *Dimensionality Reduction, Feature Extraction, and Manifold Learning*.

## Your tasks (in `dim_reduction.py`)

1. `numpy_variance_ratio(X)`: explained variance ratios from your own eigen decomposition (like maths Day 10)
2. `components_for(X, target)`: `n_components_` of `PCA(n_components=target)`
3. `reconstruction_error(X, k)`: mean squared error after compressing to `k` components
4. `pca_classifier(k)`: scaler → PCA(k) → logistic regression
5. `accuracy_by_components(X_train, X_test, y_train, y_test, ks)`: dict `k → test accuracy`

## How to check your work

```bash
cd "Day22 - Dimensionality Reduction"
python -m pytest -v
python dim_reduction.py
```

<details>
<summary>💡 Hints</summary>

* NumPy version: centre `X`, `np.linalg.eigvalsh(np.cov(Xc, rowvar=False))`, reverse to descending, divide by the sum.
* `PCA(n_components=k, random_state=0)` makes the results reproducible.

</details>

## Stretch goals ⭐

1. Plot an original digit next to its reconstruction with 5, 15 and 40 components (`plt.imshow(x.reshape(8, 8))`).
2. Run `TSNE(random_state=0)` on the digits and colour the 2D points by label. Compare with the first two PCA components.

## Self-check questions

* Why can accuracy with 20 components be almost as good as with all 64?
* Why should you not use t SNE output as features for a classifier?
