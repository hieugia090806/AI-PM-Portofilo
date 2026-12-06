# Day 26: Feature Engineering 🧪

> **Phase 3: Applied pandas** · ⏱️ 60 minutes

## What you will learn

Turn raw tables into a **model-ready feature table**: one row per customer, numeric columns only, a target column and a train/test label. This is the most valuable pandas skill for an AI engineer. You will build the same features you computed in SQL Days 28 and 29 (RFM, one-hot encoding, hash split) and compare.

## Concepts

| Feature step | pandas |
|--------------|--------|
| Recency, Frequency, Monetary | `groupby().agg(...)` + date maths |
| Scores 1 to 5 (like `NTILE(5)`) | `pd.qcut(s.rank(method="first"), 5, labels=[1, 2, 3, 4, 5])` |
| One-hot encoding | `pd.get_dummies(df["region"], prefix="region", dtype=int)` |
| Standardise | `(x - x.mean()) / x.std(ddof=0)` |
| Reproducible split | a hash of the id, not a random draw |
| Join everything | `merge` on `customer_id` |

### ⚠️ Data leakage

A feature must only use information you would have **at prediction time**. `churn_predictions.churn_score` is another model's output: putting it into your features would be cheating (and a test checks you do not). Also: compute scaling statistics on the **train** set only in real projects (stretch goal).

## Your tasks (in `features.py`)

1. `rfm_table` 2. `rfm_scores` 3. `one_hot_region` 4. `standardise` 5. `hash_split`
6. `build_feature_table`: everything together, with the target `churned`.

## How to check your work

```bash
cd "Day26 - Feature Engineering"
python -m pytest -v
python features.py
```

<details>
<summary>💡 Hints</summary>

* Give customers with orders but no payments `monetary = 0`: `spend.reindex(rfm.index).fillna(0)`.
* Recency: a **small** number of days is good, so rank it descending before `qcut` to give recent customers score 5.

</details>

## Stretch goals ⭐

1. Fit `standardise` on the train rows only and apply the same mean/std to the test rows.
2. Add features: `avg_order_value`, `distinct_categories`, `reviews_written`, `share_of_store_orders`.

## Self-check questions

* Why is one-hot encoding needed for a column like `region` in most models?
* Give an example of a feature that would leak the target in this churn problem.
