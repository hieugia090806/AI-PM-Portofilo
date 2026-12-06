# Day 30: Capstone, Churn Prediction Project 🎓🚀

> **Phase 3: Applied pandas** · ⏱️ 2 to 3 hours

## What you will build

A complete, honest machine learning project with **only pandas and NumPy**: define the problem without leakage, build features, train a logistic regression from scratch with gradient descent, evaluate it against a baseline and write a report. It uses almost every day of this course (and Day 06 of the NumPy phase in particular).

```
2025-01 ────────── history window ────────── 2026-03-01 ──── outcome window ──── 2026-06-30
         features are computed from here only    CUTOFF       label: did they order again?
```

### Why the time split?

VinaShop's `churn_predictions.actual_churn` was defined as "no order in the last 120 days". If you used `recency_days` measured at 2026-06-30 as a feature, the model would just read the answer: **data leakage**. Real churn models always separate a feature window from a label window, as you do here.

## Tasks (in `churn_project.py`)

| Step | Functions |
|------|-----------|
| 1. Labels | `split_by_time`, `make_labels` |
| 2. Features (history only) | `make_features`, `build_dataset` |
| 3. Model | `standardise` (train statistics only!), `sigmoid`, `train_logistic_regression`, `predict_proba`, `log_loss` |
| 4. Evaluation and report | `evaluate` (incl. AUC), `run`, `write_report` |

Logistic regression in one picture:

```
p = sigmoid(w0 + w1·x1 + ... + wk·xk)          sigmoid(z) = 1 / (1 + e^-z)
repeat: w ← w − lr · (Xᵀ (p − y) / n + λ·w)     (gradient descent on log loss)
```

## How to check your work

```bash
cd "Day30 - Capstone Churn Project"
python -m pytest -v
python churn_project.py        # prints and saves churn_report.md
```

## Reading your results honestly

With only 46 customers and a test set of 8, the test metrics are **very noisy**. The model scores well on train (AUC around 0.97) and decently on test (AUC around 0.83), but its test accuracy only ties the "always predict the majority class" baseline. That is a valuable lesson, not a failure: always compare with a baseline, and say when the data is too small to conclude. In the report, look at the weights too. Which behaviour signals churn, and does it make business sense?

<details>
<summary>💡 Hints</summary>

* `make_features`: build each feature as a Series indexed by `customer_id`, then `reindex(base.index).fillna(0)` for customers who have none.
* `standardise`: replace a zero std by 1 so constant columns do not divide by zero.
* Debug the model on the small synthetic test first (`test_logistic_regression_learns`).

</details>

## Stretch goals ⭐

1. Try different cutoffs (2026-01-01, 2026-02-01): how stable are the results?
2. Compare with scikit-learn's `LogisticRegression` and `roc_auc_score` (`pip install scikit-learn`).
3. Add features: favourite channel (one-hot), share of discounted items, days between orders.
4. Publish this project on GitHub with the report: it shows data cleaning, SQL-style thinking, feature engineering, modelling and honest evaluation in one place.

## Course review 🏁

From `np.array` to an end-to-end ML project: arrays, broadcasting, linear algebra, pandas I/O, cleaning, transforming, grouping, joining, reshaping, time series, text, validation, statistics, features, evaluation, performance and SQL integration. Next steps: **matplotlib/seaborn** for charts, then **scikit-learn** for models.
