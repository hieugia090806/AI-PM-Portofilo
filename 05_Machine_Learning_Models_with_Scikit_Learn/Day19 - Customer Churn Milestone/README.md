# Day 19: Customer Churn Milestone 🏁

> **Phase 3: Classification (milestone)** · ⏱️ 90 minutes

## What you will learn

A complete classification project the way a data team would deliver it to the marketing department. You compare four model families fairly with cross validation, pick the best by ROC AUC, choose a decision threshold from **out of fold** predictions on the training set (never from the test set), evaluate once on the test set, translate the result into **money** (vouchers sent vs customers saved), and write a short Markdown report.

## Concepts

| Step | Tool |
|------|------|
| Preprocess raw rows | `ColumnTransformer` (impute, scale, one hot) inside each pipeline |
| Fair comparison | `cross_val_score(pipe, X_train, y_train, cv=StratifiedKFold(5, shuffle=True, random_state=0), scoring="roc_auc")` |
| Threshold without peeking | `cross_val_predict(..., method="predict_proba")` gives a score for every **training** row from a model that did not see it |
| Business value | each flagged churner who is saved is worth `value_saved`; each voucher costs `voucher_cost` |
| Report | a Markdown file a manager can read in one minute |

## Reading from your library 📚

* **HOML**, Ch. 2 (the full project checklist, Appendix A *Machine Learning Project Checklist* in some editions).
* **DMLS**, Ch. 6 *Model Development and Offline Evaluation* (model selection, evaluation beyond a single metric).
* **MLE** (Burkov), chapter *Model Evaluation*.

## Your tasks (in `churn_classifier.py`)

1. `make_pipeline_for(model)`: preprocessor + model
2. `compare(train, candidates)`: DataFrame `auc_mean`, `auc_std` per model, best first
3. `oof_scores(pipe, train)`: out of fold probabilities for the training rows
4. `threshold_for_recall(y, scores, target)`: reuse your Day 12 idea
5. `test_report(pipe, train, test, threshold)`: dict `auc`, `precision`, `recall`, `flagged`
6. `campaign_value(y, flagged, voucher_cost, value_saved, save_rate)`: net value of sending vouchers to the flagged customers
7. `write_report(path, results)`: Markdown report

## How to check your work

```bash
cd "Day19 - Customer Churn Milestone"
python -m pytest -v
python churn_classifier.py      # writes churn_report.md
```

<details>
<summary>💡 Hints</summary>

* Campaign value: every flagged customer costs `voucher_cost`; every flagged **true churner** is saved with probability `save_rate`, which earns `value_saved`. Value = `save_rate · value_saved · TP − voucher_cost · flagged`.
* The report template is in the docstring of `write_report`.

</details>

## Stretch goals ⭐

1. Choose the threshold that **maximises campaign value** on the out of fold scores instead of a fixed recall.
2. Add the native categorical `HistGradientBoostingClassifier` from Day 17 as a fifth candidate.

## Self-check questions

* Why is choosing the threshold on the test set a form of cheating?
* If the voucher cost doubles, should the threshold go up or down?
