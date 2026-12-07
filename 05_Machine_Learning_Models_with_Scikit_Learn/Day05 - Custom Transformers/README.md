# Day 05: Custom Transformers 🛠️

> **Phase 1: Foundations** · ⏱️ 60 minutes

## What you will learn

Real projects always need a step scikit-learn does not ship: a domain feature, a special clipping rule, a smarter encoding. Write it as a **transformer class** and it plugs into pipelines, cross validation, grid search and `joblib` saving like any built in step. Today you write three: a ratio feature maker, an outlier clipper that **learns** its limits, and a **target encoder** for districts with smoothing.

## Concepts

| Rule | Why |
|------|-----|
| Inherit `BaseEstimator, TransformerMixin` | free `get_params`/`set_params` (needed by `clone` and grid search) and `fit_transform` |
| `__init__` only stores its arguments, with the same names | `clone()` rebuilds the object from them |
| `fit(X, y=None)` learns, stores attributes ending in `_`, returns `self` | the scikit-learn convention for fitted state |
| `transform(X)` never learns | so test data cannot leak into the model |
| Target encoding with smoothing | `(n · mean_category + m · mean_global) / (n + m)`; rare districts are pulled to the global mean |
| `FunctionTransformer(np.log1p, inverse_func=np.expm1)` | a stateless transformer from any function |

## Reading from your library 📚

* **HOML**, Ch. 2, section *Custom Transformers*.
* **DMLS**, Ch. 5 *Feature Engineering* (common operations and, importantly, how features can leak target information).

## Your tasks (in `custom_transformers.py`)

1. `RatioFeatures`: adds `area_per_bedroom` and `bath_per_bed` to a DataFrame (stateless)
2. `QuantileClipper(lower, upper)`: `fit` learns `lower_` and `upper_` quantiles per column; `transform` clips
3. `SmoothedTargetEncoder(column, m)`: `fit(X, y)` learns `global_mean_` and `mapping_`; `transform` replaces the column with the encoded value (unseen categories → global mean)
4. `log_transformer()`: a `FunctionTransformer` for `log1p` with its inverse

## How to check your work

```bash
cd "Day05 - Custom Transformers"
python -m pytest -v
python custom_transformers.py
```

<details>
<summary>💡 Hints</summary>

* Always `X = X.copy()` before adding columns, so the caller's DataFrame is not modified.
* `QuantileClipper`: `X.quantile(self.lower)` gives one value per column; `X.clip(lower=..., upper=..., axis=1)` clips each column with its own limits.
* Target encoder: `stats = y.groupby(X[self.column]).agg(["mean", "count"])`.

</details>

## Stretch goals ⭐

1. Use `SmoothedTargetEncoder` **inside** `cross_val_score`. Then compute the encoding on the whole dataset first and cross validate again. Which score is too optimistic, and why?
2. scikit-learn 1.3+ has `TargetEncoder` built in. Compare it with yours.

## Self-check questions

* Why would a target encoder without smoothing overfit on a district with only 3 listings?
* What breaks if your `__init__` renames its argument (`self.c = column`)?
