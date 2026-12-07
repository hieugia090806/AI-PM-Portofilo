# Day 17: Gradient Boosting 🚀

> **Phase 3: Classification** · ⏱️ 60 minutes

## What you will learn

Forests build trees **independently** and average them. **Gradient boosting** builds small trees **one after another**, each one correcting the errors of the ensemble so far: literally gradient descent (maths Day 14) in the space of functions. Boosted trees (XGBoost, LightGBM, CatBoost, scikit-learn's `HistGradientBoosting`) win most competitions and power most production models on tabular data. Today you watch a boosted model improve stage by stage, use **early stopping**, feel the learning rate vs number of trees trade off, and let `HistGradientBoostingClassifier` handle categories natively.

## Concepts

| Concept | Meaning |
|---------|---------|
| `GradientBoostingClassifier(n_estimators, learning_rate, max_depth=3)` | classic boosting with shallow trees |
| `staged_predict_proba(X)` | predictions after 1, 2, ..., n trees: find where the test score peaks |
| Learning rate | each tree's contribution is shrunk; smaller rate needs more trees but generalises better |
| `HistGradientBoostingClassifier` | bins features into histograms: much faster on large data, handles `NaN` natively |
| Early stopping | `early_stopping=True` keeps a validation slice and stops when it stops improving (`n_iter_`) |
| Native categories | `categorical_features="from_dtype"` with pandas `category` columns: no one hot needed |

## Reading from your library 📚

* **HOML**, Ch. 7, sections *Boosting* (AdaBoost, gradient boosting, histogram based gradient boosting) and *Stacking*.
* **IMLP**, Ch. 2, section *Gradient boosted regression trees*.
* **ESL** (maths course) Ch. 10 *Boosting and Additive Trees* for the theory.

## Your tasks (in `boosting.py`)

1. `staged_auc(X_train, X_test, y_train, y_test, n_estimators, learning_rate)`: list of test AUC after each stage
2. `best_stage(aucs)`: `(number of trees, auc)` at the peak
3. `hgb_early_stopping(X_train, y_train)`: fitted `HistGradientBoostingClassifier` with early stopping; return `(model, n_iter_)`
4. `learning_rate_table(...)`: dict `lr → (best number of trees, best AUC)`
5. `native_categorical_auc(df_train, df_test)`: AUC of HGB using pandas categories directly
6. `compare_cv(models, X, y)`: dict name → mean 5 fold AUC

## How to check your work

```bash
cd "Day17 - Gradient Boosting"
python -m pytest -v
python boosting.py
```

<details>
<summary>💡 Hints</summary>

* `[roc_auc_score(y_test, p[:, 1]) for p in model.staged_predict_proba(X_test)]`.
* For native categories: `df[col] = df[col].astype("category")` for the three text columns, then `HistGradientBoostingClassifier(categorical_features="from_dtype", random_state=0)`.

</details>

## Stretch goals ⭐

1. `pip install xgboost lightgbm` and compare `XGBClassifier` and `LGBMClassifier` with your best model.
2. Plot `staged_auc` for learning rates 1.0, 0.1 and 0.01 on one chart.

## Self-check questions

* Why does boosting use shallow trees while random forests use deep ones?
* What happens with learning rate 1.0, and why does the test AUC fall after the peak?
