# Day 26: Model Interpretation 🔍

> **Phase 5: Model Selection and Engineering** · ⏱️ 60 minutes

## What you will learn

"Why did the model say this customer will churn?" A model nobody can explain rarely gets deployed, and regulators in finance and health increasingly require answers. Today you use three model agnostic tools: **permutation importance** (how much does the score drop if one feature is shuffled?), **partial dependence** (how does the average prediction change as one feature changes?), and a **local explanation** for a single customer from a linear model, the exact idea behind SHAP values for linear models. You also see why impurity importances from trees can mislead.

## Concepts

| Tool | Answers |
|------|---------|
| `permutation_importance(model, X_test, y_test, scoring="roc_auc", n_repeats=5)` | which features does the model really rely on, measured on held out data? |
| Impurity importance (`feature_importances_`) | fast, but computed on training data and biased towards features with many values |
| `partial_dependence(model, X, [feature], grid_resolution=10)` | the average prediction when everyone gets the same value of that feature |
| Linear contribution | `coef_j · z_j` with `z` the standardised value; the contributions plus the intercept add up exactly to the logit |

## Reading from your library 📚

* **IML** (Interpretable Machine Learning, Molnar), chapters *Permutation Feature Importance*, *Partial Dependence Plot (PDP)*, *Linear Regression* (interpretation of weights) and *Shapley Values* / *SHAP*.
* **HOML**, Ch. 7, section on feature importance in random forests.

## Your tasks (in `interpretation.py`)

1. `permutation_top(model, X, y, k)`: Series of the `k` largest mean importances
2. `importance_ranks(forest, X, y)`: DataFrame with the rank of each feature by impurity and by permutation importance
3. `pdp_curve(model, X, feature)`: `(grid values, average predicted probability)`
4. `linear_contributions(pipe, x_row)`: Series of `coef · z` per feature for one customer
5. `top_reasons(pipe, x_row, k)`: the `k` features that push this customer's churn risk **up** the most

## How to check your work

```bash
cd "Day26 - Model Interpretation"
python -m pytest -v
python interpretation.py
```

<details>
<summary>💡 Hints</summary>

* `result.importances_mean` holds one value per column of `X`.
* Newer scikit-learn refuses partial dependence on **integer** columns (rounding problems). `churn_xy()` already returns floats; with your own data use `X.astype(float)`.
* `partial_dependence` returns a bunch; the grid is in `["grid_values"][0]` and the curve in `["average"][0]` (very old versions used `"values"`).
* For the linear pipeline `pipe = make_pipeline(StandardScaler(), LogisticRegression())`: `z = pipe[0].transform(x_row)`, contributions `= pipe[-1].coef_[0] * z[0]`.

</details>

## Stretch goals ⭐

1. `pip install shap` and compare `shap.LinearExplainer` with your `linear_contributions`.
2. Draw a PDP with `PartialDependenceDisplay.from_estimator` for `days_since_last_order` and `tenure_months`.

## Self-check questions

* A feature has high impurity importance but near zero permutation importance. What does that tell you?
* Why can a partial dependence plot mislead when two features are strongly correlated?
