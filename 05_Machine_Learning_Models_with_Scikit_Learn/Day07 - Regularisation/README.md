# Day 07: Regularisation (Ridge, Lasso, Elastic Net) 🎚️

> **Phase 2: Regression** · ⏱️ 45 to 60 minutes

## What you will learn

With many features or few rows, plain least squares overfits: weights become huge and unstable. **Regularisation** adds a penalty on the size of the weights. **Ridge** (L2) shrinks all weights smoothly; **Lasso** (L1) pushes some exactly to zero, so it also **selects features**; **Elastic Net** mixes both. You implemented ridge by hand in maths Day 27; today you trace the **regularisation path**, watch Lasso drop features one by one, and let cross validation pick `alpha`. The data is scikit-learn's built in **diabetes** dataset (10 medical measurements → disease progression after one year).

## Concepts

| Model | Loss | Effect |
|-------|------|--------|
| `Ridge(alpha)` | `‖y − Xw‖² + α ‖w‖²` | shrinks every weight, never exactly 0 |
| `Lasso(alpha)` | `(1/2n) ‖y − Xw‖² + α ‖w‖₁` | many weights become exactly 0 |
| `ElasticNet(alpha, l1_ratio)` | a mix of both | handles groups of correlated features |
| `RidgeCV(alphas)`, `LassoCV(cv=5)` | try many `alpha` values with cross validation | pick `alpha_` automatically |
| Scale first! | the penalty treats all weights alike, so features must be on comparable scales | `make_pipeline(StandardScaler(), Ridge())` |

## Reading from your library 📚

* **HOML**, Ch. 4, section *Regularized Linear Models* (ridge, lasso, elastic net, early stopping).
* **IMLP**, Ch. 2, sections on *Ridge regression* and *Lasso*.
* **ESL** (from the maths course) Sec. 3.4 if you want the theory, Fig. 3.8 and 3.10 show the same paths you will compute.

## Your tasks (in `regularization.py`)

1. `load_diabetes_xy()`: `(X DataFrame, y Series)`
2. `ridge_path(X, y, alphas)`: array `(len(alphas), n_features)` of coefficients of a scaled Ridge
3. `lasso_nonzero(X, y, alphas)`: list of how many coefficients are non zero for each alpha
4. `lasso_selected(X, y, alpha)`: names of the features Lasso keeps
5. `best_ridge_alpha(X, y, alphas)`: `RidgeCV` inside a scaling pipeline
6. `cv_r2(model, X, y)`: mean 5 fold R² of a scaled model

## How to check your work

```bash
cd "Day07 - Regularisation"
python -m pytest -v
python regularization.py
```

<details>
<summary>💡 Hints</summary>

* The model is the last step of the pipeline: `pipe[-1].coef_`.
* Lasso may warn about convergence for tiny alphas; `Lasso(alpha=a, max_iter=10_000)` fixes that.

</details>

## Stretch goals ⭐

1. Plot `ridge_path` and a Lasso path on a log x axis (like ESL Fig. 3.8).
2. Duplicate a feature (`X["bmi_copy"] = X["bmi"]`). How do Ridge and Lasso share the weight between the copies?

## Self-check questions

* Which feature survives the strongest Lasso penalty, and what does that suggest about it?
* Why must you never choose `alpha` by looking at the test set?
