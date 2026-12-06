-- Day 28: Analytics patterns (funnels, cohorts, RFM, Pareto)
-- A "valid order" is an order whose status is not 'cancelled'. Today = 2026-06-30.
-- How to use this file:
--   * Write ONE SQL statement under each "-- name:" block (CTEs with WITH count as one statement).
--   * Do not rename or delete the "-- name:" lines: the tests look for them.
--   * Try a single query:   python run.py DAY NAME      (from the top folder)
--   * Grade the whole day:  python -m pytest -v          (from this folder)

-- name: q1_conversion_funnel
-- Task: For each funnel step ('view', 'add_to_cart', 'checkout', 'purchase') show step, users (distinct customers
--   with that event) and pct_of_viewers (users / users who viewed * 100, 1 decimal). Order by funnel order.


-- name: q2_conversion_by_device
-- Task: Per device: device, view_events, purchase_events and conversion_pct (purchases / views * 100, 1 decimal).
--   Order by conversion_pct descending.


-- name: q3_cohort_activity
-- Task: Cohort = month of a customer's FIRST valid order. For cohorts in 2025 show cohort_month, month_offset
--   (months between cohort month and the order month: (year diff) * 12 + (month diff)) and active_customers
--   (distinct customers with a valid order in that month). Order by cohort_month, month_offset.


-- name: q4_cohort_retention
-- Task: For 2025 cohorts: cohort_month, cohort_size, retained_3m (customers of the cohort who placed a valid
--   order 1, 2 or 3 months after their cohort month) and retention_3m_pct (1 decimal). Order by cohort_month.


-- name: q5_rfm_scores
-- Task: RFM for every customer with a payment. recency_days = days from their latest valid order to 2026-06-30;
--   frequency = valid orders; monetary = total payments. Scores 1-5 with NTILE(5):
--   r_score ordered by recency_days DESC (recent = 5), f_score by frequency ASC, m_score by monetary ASC,
--   each with customer_id as tie breaker. Columns: customer_id, recency_days, frequency, monetary, r_score,
--   f_score, m_score. Order by customer_id.


-- name: q6_rfm_segments
-- Task: Reuse q5 as a CTE and label each customer: 'Champions' (r >= 4 and f >= 4), 'At Risk' (r <= 2 and f >= 3),
--   'New or Promising' (r >= 4 and f <= 2), 'Hibernating' (r <= 2 and f <= 2), else 'Regular'.
--   Show segment, customers and avg_monetary (0 decimals). Order by customers descending, then segment.


-- name: q7_pareto
-- Task: The 80/20 rule: one row with total_customers (customers with payments), customers_for_80pct (the smallest
--   number of top spenders whose cumulative spend reaches 80% of all revenue) and pct_of_customers (1 decimal).

