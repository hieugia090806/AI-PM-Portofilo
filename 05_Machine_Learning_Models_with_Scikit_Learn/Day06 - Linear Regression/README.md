# Day 06: Linear Regression 📏

> **Phase 2: Regression** · ⏱️ 45 to 60 minutes

## What you will learn

You derived linear regression yourself in the maths course (normal equation, Day 06; gradient descent, Day 27). Today you use scikit-learn's `LinearRegression`, confirm it gives **exactly** the same weights as your NumPy least squares, and focus on what practitioners care about: reading coefficients, choosing the right metric, and looking at residuals. Predicting **log price** makes each coefficient a percentage effect, which is how real estate analysts talk.

## Concepts

| Concept | Meaning |
|---------|---------|
| `LinearRegression().fit(X, y)` | least squares; learns `coef_` and `intercept_` |
| MAE | average absolute error, same unit as `y`, robust |
| RMSE | `√MSE`, punishes big misses more |
| R² | share of the variance explained (1 = perfect, 0 = predicting the mean) |
| Log target | `y = log(price)`: a coefficient `b` means "+1 unit of the feature ⇒ price × e^b", i.e. `100 (e^b − 1)` % |
| One hot with `drop_first=True` | each district coefficient is relative to the dropped (baseline) district |
| Residuals | `y − ŷ`; patterns in them reveal what the model misses |

## Reading from your library 📚

* **HOML**, Ch. 4 *Training Models*, section *Linear Regression* (the normal equation and its computational complexity).
* **MML** (Mathematics for Machine Learning, Deisenroth, Faisal, Ong), Ch. 9 *Linear Regression* (the maximum likelihood view that links to your Day 23).
* **IMLP**, Ch. 2, section *Linear models for regression*.

## Your tasks (in `linear_models.py`)

1. `design(df)`: X with the numeric columns (median filled), plus district dummies (`drop_first=True`); y = log price
2. `fit_linear(X, y)`
3. `coefficients(model, columns)`: Series sorted from largest to smallest
4. `regression_metrics(y_true, y_pred)`: dict with `mae`, `rmse`, `r2`
5. `max_difference_from_lstsq(X, y)`: largest absolute difference between sklearn's weights and `np.linalg.lstsq`
6. `percent_effect(b)`: `100 (e^b − 1)`

## How to check your work

```bash
cd "Day06 - Linear Regression"
python -m pytest -v
python linear_models.py
```

<details>
<summary>💡 Hints</summary>

* `pd.get_dummies(df["district"], prefix="district", drop_first=True, dtype=float)`; then `pd.concat([...], axis=1)`.
* For `lstsq`, add a column of ones first and compare `[intercept_, *coef_]` with the solution.
* `mean_absolute_error`, `root_mean_squared_error` (or `np.sqrt(mean_squared_error(...))`) and `r2_score` live in `sklearn.metrics`.

</details>

## Stretch goals ⭐

1. Plot residuals against predicted values. Do you see a funnel shape on the raw price scale but not on the log scale?
2. Fit on raw price instead of log price and compare test RMSE **in billions** (remember to `np.exp` the log predictions back).

## Self-check questions

* Why is `building_age`'s coefficient negative, and how much does one extra year cost in %?
* Why must one district be dropped when the model has an intercept? (Think: the dummies always sum to 1.)
