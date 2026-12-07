# Day 04: Pipelines 🔗

> **Phase 1: Foundations** · ⏱️ 45 to 60 minutes

## What you will learn

A **Pipeline** chains preprocessing and a model into one estimator. Calling `fit` runs every step in order on the training data; calling `predict` replays the same steps on new data. This removes a whole class of bugs (forgetting a step, fitting a scaler on test data), makes cross validation leak free, and gives you one object to save and deploy. Today you wrap yesterday's preprocessor and a Ridge regression into a pipeline that prices apartments from raw rows.

## Concepts

| Concept | Code |
|---------|------|
| Pipeline | `Pipeline([("prep", preprocessor), ("model", Ridge())])` |
| Access a step | `pipe.named_steps["prep"]` or `pipe[:-1]` (everything but the model) |
| Change a nested hyperparameter | `pipe.set_params(model__alpha=10)` (step name, two underscores, parameter) |
| Feature names after preprocessing | `pipe[:-1].get_feature_names_out()` |
| Leak free cross validation | `cross_val_score(pipe, X, y, cv=5, scoring="neg_root_mean_squared_error")` refits **everything** inside each fold |
| Predict raw rows | `pipe.predict(pd.DataFrame([listing_dict]))` |

scikit-learn scorers are "higher is better", so errors are returned negated: flip the sign.

## Reading from your library 📚

* **IMLP**, Ch. 6 *Algorithm Chains and Pipelines* (why pipelines prevent information leakage, `make_pipeline`, grid search over pipelines).
* **HOML**, Ch. 2, section *Transformation Pipelines*.

## Your tasks (in `pipelines.py`)

1. `make_model_pipeline(model)`: preprocessor (provided) + model, steps named `"prep"` and `"model"`
2. `fit_and_r2(pipe, train, test)`
3. `feature_names(pipe)`: names produced by the fitted preprocessing step
4. `cv_rmse(pipe, df, cv)`: mean RMSE (a positive number) over the folds
5. `with_alpha(pipe, alpha)`: a **copy** of the pipeline with a new Ridge alpha (use `sklearn.base.clone`)
6. `predict_listing(pipe, listing)`: predicted price for one dict

## How to check your work

```bash
cd "Day04 - Pipelines"
python -m pytest -v
python pipelines.py
```

<details>
<summary>💡 Hints</summary>

* `X = df[FEATURES]`, `y = df[TARGET]` everywhere, so extra columns such as `listing_id` never reach the model.
* `clone(pipe)` gives an unfitted copy with the same settings; then call `.set_params(model__alpha=alpha)` on the copy.

</details>

## Stretch goals ⭐

1. Display the pipeline in a Jupyter notebook: scikit-learn draws it as a diagram.
2. Swap `Ridge` for `KNeighborsRegressor` in one line and compare `cv_rmse`.

## Self-check questions

* Why is `cross_val_score` on a pipeline safe from leakage, but on pre scaled data it is not?
* After `fit`, where does the pipeline keep the district categories it saw?
