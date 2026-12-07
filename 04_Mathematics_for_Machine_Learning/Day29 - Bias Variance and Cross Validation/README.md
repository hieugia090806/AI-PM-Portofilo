# Day 29: Bias, Variance and Cross Validation ⚖️

> **Phase 4: Machine Learning from Scratch** · ⏱️ 60 minutes

## What you will learn

A model that is too simple misses the pattern (**high bias**, underfitting). A model that is too flexible memorises noise (**high variance**, overfitting). Test error is roughly `bias² + variance + noise`, and the art of ML is finding the sweet spot. Today you **measure** bias and variance directly by refitting polynomials on many fresh datasets, then use **k fold cross validation** to pick the polynomial degree and the ridge strength the honest way: without touching the test set.

## Concepts

| Concept | Formula / idea |
|---------|----------------|
| True function | `f(x) = sin(2πx)`, data `y = f(x) + noise` |
| Average prediction | `ḡ(x) = mean over datasets of ĝ_d(x)` |
| Bias² | `mean_x (ḡ(x) − f(x))²` |
| Variance | `mean_x var_d(ĝ_d(x))` |
| k fold CV | split the data into `k` folds; train on `k − 1`, validate on the remaining one; average the `k` validation errors |
| Ridge for polynomials | `(Aᵀ A + λ D) c = Aᵀ y`, `D = diag(0, 1, ..., 1)` (Day 27 again) |

## Reading from your library 📚

* **ESL**, Sec. 7.2 and 7.3 *Bias, Variance and Model Complexity* (Fig. 7.1 and the decomposition 7.9), Sec. 7.10 *Cross Validation*.
* **ESL**, Sec. 2.9 *Model Selection and the Bias Variance Tradeoff*.

## Your tasks (in `bias_variance.py`)

1. `fit_poly(x, y, degree, lam)` (ridge when `lam > 0`) and 2. `predict_poly(c, x)`
3. `kfold_indices(n, k, seed)`: list of `(train_idx, val_idx)`, folds from one shuffled permutation split with `np.array_split`
4. `cv_mse(x, y, degree, k, lam, seed)`
5. `choose(x, y, candidates, k, seed)`: the `(degree, lam)` pair with the lowest CV error
6. `bias_variance(degree, lam, n_datasets, n_points, seed)`: return `(bias2, variance)` on `X_GRID`

## How to check your work

```bash
cd "Day29 - Bias Variance and Cross Validation"
python -m pytest -v
python bias_variance.py
```

<details>
<summary>💡 Hints</summary>

* `kfold_indices`: `folds = np.array_split(rng.permutation(n), k)`; validation is `folds[i]`, training is `np.concatenate` of the others.
* `bias_variance`: for each dataset draw `x, y = make_data(n_points, rng)`, fit, predict on `X_GRID`; stack predictions into a `(n_datasets, len(X_GRID))` array, then use `.mean(axis=0)` and `.var(axis=0)`.

</details>

## Stretch goals ⭐

1. Plot bias², variance and their sum against degree 0 to 12. Find the U shape of Fig. 7.1 in ESL.
2. Repeat with 200 points per dataset instead of 30. Which component shrinks, and why?

## Self-check questions

* Why is choosing the degree using the **test** set cheating?
* How does increasing `λ` move a degree 12 model along the bias variance trade off?
