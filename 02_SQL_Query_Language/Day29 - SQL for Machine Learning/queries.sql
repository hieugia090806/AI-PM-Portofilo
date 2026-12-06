-- Day 29: SQL for Machine Learning
-- A "valid order" is an order whose status is not 'cancelled'. Today = 2026-06-30.
-- How to use this file:
--   * Write ONE SQL statement under each "-- name:" block (CTEs with WITH count as one statement).
--   * Do not rename or delete the "-- name:" lines: the tests look for them.
--   * Try a single query:   python run.py DAY NAME      (from the top folder)
--   * Grade the whole day:  python -m pytest -v          (from this folder)

-- name: q1_feature_table
-- Task: One row per customer (ALL 60) with model features:
--   customer_id, age (2026 - birth_year, NULL if unknown), tenure_days (signup_date to 2026-06-30, INTEGER),
--   valid_orders (0 if none), total_spent (0 if none), avg_order_value (total_spent / valid_orders, 0 decimals,
--   NULL if no valid orders), days_since_last_order (INTEGER, NULL if none), distinct_categories (categories bought in
--   valid orders, 0 if none) and reviews (0 if none). Order by customer_id.


-- name: q2_missing_values_report
-- Task: A missing value report for customers: column_name ('email', 'phone', 'birth_year'), missing (count of NULLs)
--   and missing_pct (1 decimal). Build it with UNION ALL. Order by missing descending.


-- name: q3_impute_birth_year
-- Task: Mean imputation: customer_id, birth_year_filled (birth_year, or the average birth_year rounded to an
--   INTEGER when missing) and was_missing (1/0 flag, a useful extra feature). Order by customer_id.


-- name: q4_min_max_scaling
-- Task: For customers with payments: customer_id, total_spent and spend_scaled = (x - min) / (max - min) over all
--   such customers, 4 decimals. Use MIN() OVER () and MAX() OVER (). Order by customer_id.


-- name: q5_channel_one_hot
-- Task: Pivot / one-hot style counts per customer (ALL 60): customer_id, web_orders, app_orders, store_orders
--   (valid orders through each channel, 0 if none). Order by customer_id.


-- name: q6_train_test_split
-- Task: A deterministic 80/20 split: a customer is 'test' when (customer_id * 37) % 10 >= 8, else 'train'.
--   Show split, customers and churn_rate_pct (average of churn_predictions.actual_churn * 100, 1 decimal).
--   Order by split.


-- name: q7_confusion_matrix
-- Task: From churn_predictions: actual_churn, predicted_churn and customers, for all 4 combinations.
--   Order by actual_churn descending, predicted_churn descending.


-- name: q8_model_metrics
-- Task: One row with accuracy, precision, recall and f1 of the churn model (positive class = churn = 1), 3 decimals.


-- name: q9_threshold_tuning
-- Task: Try the thresholds 0.3, 0.4, 0.5, 0.6 and 0.7 on churn_score (predict churn when score >= threshold).
--   Show threshold, precision and recall (3 decimals). Build the thresholds with a VALUES CTE. Order by threshold.

