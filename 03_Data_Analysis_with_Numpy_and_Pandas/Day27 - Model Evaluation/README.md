# Day 27: Model Evaluation 🎯

> **Phase 3: Applied pandas** · ⏱️ 60 minutes

## What you will learn

A model is only as good as your evaluation of it. Using VinaShop's churn model outputs, you will compute everything a data scientist reports: confusion matrix, precision, recall, F1, threshold trade-offs, the ROC curve and its AUC, and calibration. You will build them **yourself** with NumPy and pandas (no scikit-learn), so you know exactly what they mean. Your answers must match SQL Day 29.

## Concepts

```
                 predicted 0     predicted 1
actual 0         TN              FP  ← false alarm
actual 1         FN  ← missed    TP
```

| Metric | Formula | Question it answers |
|--------|---------|---------------------|
| Accuracy | (TP + TN) / all | how often is it right? (misleading with imbalanced classes) |
| Precision | TP / (TP + FP) | when it says "churn", how often is that true? |
| Recall | TP / (TP + FN) | of all churners, how many did we catch? |
| F1 | 2·P·R / (P + R) | one number balancing both |
| ROC curve | TPR vs FPR for every threshold | how well does the score rank churners above non-churners? |
| AUC | area under ROC | 0.5 = random, 1.0 = perfect ranking |
| Calibration | predicted vs actual rate per score bin | can we trust "70% chance of churn"? |

## Your tasks (in `evaluation.py`)

1. `confusion_matrix` 2. `metrics` 3. `threshold_table` 4. `best_threshold`
5. `roc_points` 6. `auc` (trapezoid rule) 7. `calibration_table`

## How to check your work

```bash
cd "Day27 - Model Evaluation"
python -m pytest -v
python evaluation.py
```

<details>
<summary>💡 Hints</summary>

* Lowering the threshold predicts "churn" more often: recall goes up, precision usually goes down.
* For the ROC curve, loop over the distinct scores from high to low (a loop over thresholds is fine).
* `groupby(..., observed=True)` hides empty categorical bins.

</details>

## Stretch goals ⭐

1. Compare your numbers with `sklearn.metrics` (`pip install scikit-learn`): `precision_score`, `roc_auc_score`.
2. Business view: a retention voucher costs 50,000 VND and saves 30% of churners worth 2,000,000 VND each. Which threshold maximises profit?

## Self-check questions

* Why can a model with 95% accuracy be useless when only 5% of customers churn?
* What does an AUC of 0.5 mean?
