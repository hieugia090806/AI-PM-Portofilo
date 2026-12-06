# Day 29: SQL for Machine Learning 🤖

> **Phase 3: Advanced** · ⏱️ 60 minutes

## What you will learn

Most of an ML project happens **before** training, and much of it is SQL: building a feature table, finding missing values, imputing and scaling, encoding categories, splitting train and test sets reproducibly, and evaluating predictions. Today you do all of that in SQL, on VinaShop's churn problem.

`churn_predictions` holds, for every customer, a model's `churn_score` (probability), its `predicted_churn` (score ≥ 0.5) and the `actual_churn` that really happened.

## Concepts

| ML step | SQL tool |
|---------|----------|
| Feature table (one row per entity) | CTEs per fact + `LEFT JOIN` + `COALESCE` (Day 20 strategy) |
| Missing value report | `SUM(col IS NULL)` + `UNION ALL` |
| Mean imputation | `COALESCE(col, (SELECT AVG(col) ...))` and a `was_missing` flag |
| Min-max scaling | `(x - MIN(x) OVER ()) / (MAX(x) OVER () - MIN(x) OVER ())` |
| One-hot / pivot | `SUM(channel = 'web') AS web_orders` |
| Reproducible split | a deterministic hash of the id: `(id * 37) % 10 >= 8` |
| Confusion matrix | `GROUP BY actual, predicted` |
| Metrics | counts of TP, FP, FN, TN in a CTE |

### Metrics refresher

```
precision = TP / (TP + FP)     "when the model says churn, how often is it right?"
recall    = TP / (TP + FN)     "of the customers who churned, how many did we catch?"
F1        = 2 * precision * recall / (precision + recall) = 2TP / (2TP + FP + FN)
```

⚠️ **Data leakage**: features must only use information available **before** the moment you predict. A feature like "orders in the next month" would make a model look perfect in testing and fail in production.

## Your tasks (in `queries.sql`)

1. **`q1_feature_table`**: One row per customer (ALL 60) with model features: customer_id, age (2026 - birth_year, NULL if unknown), tenure_days (signup_date to 2026-06-30, INTEGER), valid_orders (0 if none), total_spent (0 if none), avg_order_value (total_spent / valid_orders, 0 decimals, NULL if no valid orders), days_since_last_order (INTEGER, NULL if none), distinct_categories (categories bought in valid orders, 0 if none) and reviews (0 if none). Order by customer_id.  
   ↳ columns: `customer_id, age, tenure_days, valid_orders, total_spent, avg_order_value, days_since_last_order, distinct_categories, reviews` · rows: 60
2. **`q2_missing_values_report`**: A missing value report for customers: column_name ('email', 'phone', 'birth_year'), missing (count of NULLs) and missing_pct (1 decimal). Build it with UNION ALL. Order by missing descending.  
   ↳ columns: `column_name, missing, missing_pct` · rows: 3
3. **`q3_impute_birth_year`**: Mean imputation: customer_id, birth_year_filled (birth_year, or the average birth_year rounded to an INTEGER when missing) and was_missing (1/0 flag, a useful extra feature). Order by customer_id.  
   ↳ columns: `customer_id, birth_year_filled, was_missing` · rows: 60
4. **`q4_min_max_scaling`**: For customers with payments: customer_id, total_spent and spend_scaled = (x - min) / (max - min) over all such customers, 4 decimals. Use MIN() OVER () and MAX() OVER (). Order by customer_id.  
   ↳ columns: `customer_id, total_spent, spend_scaled` · rows: 52
5. **`q5_channel_one_hot`**: Pivot / one-hot style counts per customer (ALL 60): customer_id, web_orders, app_orders, store_orders (valid orders through each channel, 0 if none). Order by customer_id.  
   ↳ columns: `customer_id, web_orders, app_orders, store_orders` · rows: 60
6. **`q6_train_test_split`**: A deterministic 80/20 split: a customer is 'test' when (customer_id * 37) % 10 >= 8, else 'train'. Show split, customers and churn_rate_pct (average of churn_predictions.actual_churn * 100, 1 decimal). Order by split.  
   ↳ columns: `split, customers, churn_rate_pct` · rows: 2
7. **`q7_confusion_matrix`**: From churn_predictions: actual_churn, predicted_churn and customers, for all 4 combinations. Order by actual_churn descending, predicted_churn descending.  
   ↳ columns: `actual_churn, predicted_churn, customers` · rows: 4
8. **`q8_model_metrics`**: One row with accuracy, precision, recall and f1 of the churn model (positive class = churn = 1), 3 decimals.  
   ↳ columns: `accuracy, precision, recall, f1` · rows: 1
9. **`q9_threshold_tuning`**: Try the thresholds 0.3, 0.4, 0.5, 0.6 and 0.7 on churn_score (predict churn when score >= threshold). Show threshold, precision and recall (3 decimals). Build the thresholds with a VALUES CTE. Order by threshold.  
   ↳ columns: `threshold, precision, recall` · rows: 5

## How to check your work

```bash
python run.py 29 q8_model_metrics
cd "Day29 - SQL for Machine Learning" && python -m pytest -v
```

<details>
<summary>💡 Hints</summary>

* Multiply by `1.0` before dividing integers (`1.0 * tp / (tp + fp)`).
* `q5`: put the status filter in the `ON` of the LEFT JOIN (Day 12 trap) and `COALESCE` the sums.
* `q9`: cross join every threshold with every prediction, then aggregate per threshold.

</details>

## Stretch goals ⭐

1. Load `q1` into pandas with `pd.read_sql(query, conn)` and train a `LogisticRegression` from scikit-learn on it.
2. Add a feature `favourite_channel` (the channel with the most orders) using `ROW_NUMBER()`.
3. Compute ROC points for 11 thresholds (0.0 to 1.0) and plot TPR against FPR.

## Self-check questions

* Why use a hash of the id for the split instead of `RANDOM()`?
* If you lower the threshold from 0.5 to 0.3, what happens to precision and recall, and why?
