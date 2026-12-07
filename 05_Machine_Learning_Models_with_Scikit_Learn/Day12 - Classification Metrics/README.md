# Day 12: Classification Metrics 🎯

> **Phase 3: Classification** · ⏱️ 60 minutes

## What you will learn

"92% accuracy" means nothing until you know the class balance and the cost of each mistake. Today you predict which VinaShop style customers will **churn** (stop buying) and evaluate the scores properly: the confusion matrix, precision, recall, F1, ROC AUC and the precision recall AUC. Then you choose a threshold the way a business would: to **catch at least 70% of churners**, or to **minimise the total cost** of retention vouchers and lost customers.

## Concepts

| Metric | Formula | Question it answers |
|--------|---------|---------------------|
| Precision | `TP / (TP + FP)` | of the customers we flagged, how many really churn? |
| Recall | `TP / (TP + FN)` | of the real churners, how many did we catch? |
| F1 | `2 P R / (P + R)` | one number balancing both |
| ROC AUC | area under TPR vs FPR (maths Day 15) | how well does the score **rank** churners above loyal customers? |
| Average precision | area under precision vs recall | like ROC AUC, but honest when positives are rare |
| Cost of a threshold | `cost_fp · FP + cost_fn · FN` | what does this decision rule cost the business? |

## Reading from your library 📚

* **HOML**, Ch. 3 *Classification*, section *Performance Measures* (confusion matrix, precision and recall, the precision recall trade off, ROC curve).
* **IMLP**, Ch. 5 *Model Evaluation and Improvement*, section *Evaluation Metrics and Scoring*.
* **DMLS**, Ch. 6, section *Model Offline Evaluation* (baselines and choosing metrics that match the business).

## Your tasks (in `clf_metrics.py`)

1. `confusion_counts(y, pred)`: dict `tn, fp, fn, tp`
2. `precision_recall_f1(counts)`: compute them **by hand** from the counts
3. `metrics_at(y, scores, threshold)`: dict `precision, recall, f1, accuracy` (sklearn functions)
4. `threshold_for_recall(y, scores, target)`: the **highest** threshold whose recall is at least `target`
5. `ranking_scores(y, scores)`: `(roc_auc, average_precision)`
6. `cheapest_threshold(y, scores, cost_fp, cost_fn, thresholds)`: `(threshold, cost)` with the lowest cost

## How to check your work

```bash
cd "Day12 - Classification Metrics"
python -m pytest -v
python clf_metrics.py
```

<details>
<summary>💡 Hints</summary>

* `confusion_matrix(y, pred).ravel()` returns `tn, fp, fn, tp` for 0/1 labels. Cast them to `int`.
* `precision_recall_curve(y, scores)` returns `precision, recall, thresholds`, with one more precision/recall value than thresholds; use `recall[:-1]` to pair them with `thresholds`.
* Use `zero_division=0` in `precision_score` for thresholds that flag nobody.

</details>

## Stretch goals ⭐

1. Plot the ROC curve and the precision recall curve side by side (`RocCurveDisplay`, `PrecisionRecallDisplay`).
2. Change `cost_fn` from 500 to 2 000 (thousand VND). How does the cheapest threshold move, and why?

## Self-check questions

* A model that flags every customer has recall 1. Why is it still useless?
* Why does ROC AUC not change when you change the threshold?
