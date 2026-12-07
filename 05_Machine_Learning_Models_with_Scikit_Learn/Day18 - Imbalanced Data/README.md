# Day 18: Imbalanced Data 💳

> **Phase 3: Classification** · ⏱️ 60 minutes

## What you will learn

Only about 1.3% of the 6,000 e wallet transactions in today's data are fraud. A model that says "never fraud" is 98.7% accurate and completely useless. Today you fall into the **accuracy trap** on purpose, then fix things the professional way: stratified splits, metrics that care about the rare class (recall, precision, average precision, **precision at k**), **class weights**, oversampling the minority class (**only** on the training set), and choosing the threshold that maximises F1.

## Concepts

| Technique | How |
|-----------|-----|
| Stratified split | `train_test_split(..., stratify=y)` keeps 1.3% fraud in both parts |
| Class weights | `LogisticRegression(class_weight="balanced")`: mistakes on fraud cost ~75 times more |
| Random oversampling | repeat minority rows (with replacement) in the **training** set until classes match |
| Precision at k | of the `k` most suspicious transactions, what fraction is real fraud? (what an analyst team can review per day) |
| Average precision | area under the precision recall curve (Day 12) |
| Best F1 threshold | scan the precision recall curve, pick the threshold with the largest F1 |

Never resample before splitting: copies of the same fraud row would end up in both train and test.

## Reading from your library 📚

* **DMLS**, Ch. 4 *Training Data*, section *Class Imbalance* (why it is hard, the right metrics, data level and algorithm level methods).
* **HOML**, Ch. 3, sections on precision, recall and the precision recall trade off.

## Your tasks (in `imbalance.py`)

1. `fraud_xy()`: `X` (one hot `merchant_category`), `y`
2. `accuracy_trap(X_train, X_test, y_train, y_test)`: `(dummy accuracy, dummy recall)`
3. `weighted_vs_plain(...)`: dict `"plain"` and `"balanced"` → `(precision, recall)` at threshold 0.5
4. `random_oversample(X, y, seed)`: balanced copies (minority rows sampled with replacement)
5. `precision_at_k(y, scores, k)`
6. `best_f1_threshold(y, scores)`: `(threshold, f1)`

## How to check your work

```bash
cd "Day18 - Imbalanced Data"
python -m pytest -v
python imbalance.py
```

<details>
<summary>💡 Hints</summary>

* Oversampling: `idx = rng.choice(minority_index, size=n_majority − n_minority, replace=True)`, then `pd.concat` the original and the extra rows.
* `precision_at_k`: `np.argsort(-scores)[:k]` are the top `k` rows; take the mean of `y` there.
* F1 along the curve: `2 * p * r / (p + r)` with `np.divide(..., where=(p + r) > 0)` to avoid division by zero.

</details>

## Stretch goals ⭐

1. `pip install imbalanced-learn` and try `SMOTE` inside an `imblearn.pipeline.Pipeline`. Is it better than class weights here?
2. Train `HistGradientBoostingClassifier(class_weight="balanced")` and compare average precision.

## Self-check questions

* Why does oversampling before the train/test split give an impossibly good score?
* The fraud team can review 50 transactions a day. Which metric should you report to them?
