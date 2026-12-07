# Day 30: Capstone, Predicting Late Deliveries 🛵🏆

> **Phase 5: Capstone** · ⏱️ 2 to 3 hours

## The brief

A food delivery company in Ho Chi Minh City promises a delivery time for every order. About 41% of orders arrive late, and customers who get late orders stop ordering. The operations team asks: **at the moment an order is placed, can we predict whether it will be late**, so that we can warn the customer or assign a more experienced shipper?

You have one year of orders (`deliveries.csv`, July 2025 to June 2026, sorted by time). Everything from the course comes together:

| Course skill | Where it shows up today |
|--------------|-------------------------|
| EDA, feature types (Day 02) | time features from `order_time` |
| Pipelines, ColumnTransformer (Days 03, 04) | one pipeline from raw rows |
| Leakage (Days 24, 27) | one column is only known **after** delivery |
| Time aware validation (Day 24) | train on the past, test on the future |
| Model comparison (Days 10, 19) | four candidates, `TimeSeriesSplit` CV |
| Metrics and thresholds (Day 12) | ROC AUC, precision, recall, F1 |
| Interpretation (Day 26) | permutation importance on the test months |
| Reporting (Days 10, 19) | a Markdown report for the operations team |

## Your tasks (in `delivery_model.py`)

1. `add_time_features(df)`: `hour`, `dayofweek`, `month`, `is_peak` (11, 12, 17, 18, 19 h), `is_weekend`
2. `find_leaks(df, target, threshold)`: numeric columns whose single feature AUC (or `1 − AUC`) is at least the threshold
3. `time_split(df, test_frac)`: the **last** `test_frac` of rows is the test set
4. `build_pipeline(model)`: preprocessing for `NUMERIC` and `CATEGORICAL` plus the model
5. `leaky_vs_honest_auc(train, test)`: test AUC of a decision tree **with** the leaking column, and of the honest pipeline without it
6. `compare_time_cv(train, candidates)`: mean ROC AUC with `TimeSeriesSplit(5)`, best first
7. `final_evaluation(pipe, train, test, threshold)`: dict `auc`, `precision`, `recall`, `f1`, `late_rate`
8. `top_drivers(pipe, test, k)`: the `k` most important **raw** columns by permutation importance
9. `write_report(path, results)`

## How to check your work

```bash
cd "Day30 - Capstone Late Delivery Prediction"
python -m pytest -v
python delivery_model.py        # writes delivery_report.md
```

<details>
<summary>💡 Hints</summary>

* The data is already sorted by `order_time`, so `time_split` is `df.iloc[:cut]` and `df.iloc[cut:]` with `cut = int(round(len(df) * (1 − test_frac)))`.
* Permutation importance on a **pipeline** with the raw DataFrame shuffles raw columns, which is exactly what you want to report.
* Leaky tree: `DecisionTreeClassifier(max_depth=4, random_state=0)` on `["actual_delivery_min", "promised_min"]` alone.

</details>

## Stretch goals ⭐

1. Choose the threshold that maximises F1 on out of fold training scores (Days 18 and 19) instead of 0.5.
2. Look at the error by month: is the model worse in the rainy season? Should it be retrained monthly? (Read DMLS Ch. 8 and 9 on distribution shift and continual learning.)
3. Serve the final pipeline with the Day 28 pattern.

## Reading from your library 📚

* **DMLS**, Ch. 2 *Introduction to Machine Learning Systems Design* (framing the problem), Ch. 5 (leakage) and Ch. 8 *Data Distribution Shifts and Monitoring*.
* **HOML**, Ch. 2 (the end to end checklist).
* **MLE** (Burkov), the chapters on the project lifecycle from problem framing to deployment.

## Self-check questions

* Why would a random train/test split overestimate how well the model will do next month?
* The model's top driver is `prep_time_min`. What could operations do with that insight, beyond prediction?
* Write one sentence for a manager: how many late deliveries would you catch, and at what cost in false alarms?
