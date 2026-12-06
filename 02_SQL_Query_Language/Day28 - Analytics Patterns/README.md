# Day 28: Analytics Patterns 🧠

> **Phase 3: Advanced** · ⏱️ 60 minutes

## What you will learn

Four patterns that product managers, analysts and data scientists use every week. Each is a recipe you can reuse on any dataset:

| Pattern | Business question |
|---------|-------------------|
| **Funnel** | Where do users drop off between view → cart → checkout → purchase? |
| **Cohort retention** | Of the customers who started in March, how many came back within 3 months? |
| **RFM segmentation** | Who are our champions, and who is about to churn? (Recency, Frequency, Monetary) |
| **Pareto (80/20)** | What share of customers brings 80% of revenue? |

These are also classic inputs for ML: RFM scores are strong churn features, and cohort curves are used to forecast customer lifetime value.

## Concepts reused

CTEs (Day 17), conditional aggregation (`SUM(condition)`, Day 08), date maths (Day 07), `NTILE` and running sums (Days 21 and 22).

### Month difference between two dates

```sql
(year(b) - year(a)) * 12 + (month(b) - month(a))
-- in SQLite:
(CAST(strftime('%Y', b) AS INTEGER) - CAST(strftime('%Y', a) AS INTEGER)) * 12
 + (CAST(strftime('%m', b) AS INTEGER) - CAST(strftime('%m', a) AS INTEGER))
```

## Your tasks (in `queries.sql`)

1. **`q1_conversion_funnel`**: For each funnel step ('view', 'add_to_cart', 'checkout', 'purchase') show step, users (distinct customers with that event) and pct_of_viewers (users / users who viewed * 100, 1 decimal). Order by funnel order.  
   ↳ columns: `step, users, pct_of_viewers` · rows: 4
2. **`q2_conversion_by_device`**: Per device: device, view_events, purchase_events and conversion_pct (purchases / views * 100, 1 decimal). Order by conversion_pct descending.  
   ↳ columns: `device, view_events, purchase_events, conversion_pct` · rows: 3
3. **`q3_cohort_activity`**: Cohort = month of a customer's FIRST valid order. For cohorts in 2025 show cohort_month, month_offset (months between cohort month and the order month: (year diff) * 12 + (month diff)) and active_customers (distinct customers with a valid order in that month). Order by cohort_month, month_offset.  
   ↳ columns: `cohort_month, month_offset, active_customers` · rows: 98
4. **`q4_cohort_retention`**: For 2025 cohorts: cohort_month, cohort_size, retained_3m (customers of the cohort who placed a valid order 1, 2 or 3 months after their cohort month) and retention_3m_pct (1 decimal). Order by cohort_month.  
   ↳ columns: `cohort_month, cohort_size, retained_3m, retention_3m_pct` · rows: 12
5. **`q5_rfm_scores`**: RFM for every customer with a payment. recency_days = days from their latest valid order to 2026-06-30; frequency = valid orders; monetary = total payments. Scores 1-5 with NTILE(5): r_score ordered by recency_days DESC (recent = 5), f_score by frequency ASC, m_score by monetary ASC, each with customer_id as tie breaker. Columns: customer_id, recency_days, frequency, monetary, r_score, f_score, m_score. Order by customer_id.  
   ↳ columns: `customer_id, recency_days, frequency, monetary, r_score, f_score, m_score` · rows: 52
6. **`q6_rfm_segments`**: Reuse q5 as a CTE and label each customer: 'Champions' (r >= 4 and f >= 4), 'At Risk' (r <= 2 and f >= 3), 'New or Promising' (r >= 4 and f <= 2), 'Hibernating' (r <= 2 and f <= 2), else 'Regular'. Show segment, customers and avg_monetary (0 decimals). Order by customers descending, then segment.  
   ↳ columns: `segment, customers, avg_monetary` · rows: 5
7. **`q7_pareto`**: The 80/20 rule: one row with total_customers (customers with payments), customers_for_80pct (the smallest number of top spenders whose cumulative spend reaches 80% of all revenue) and pct_of_customers (1 decimal).  
   ↳ columns: `total_customers, customers_for_80pct, pct_of_customers` · rows: 1

## How to check your work

```bash
python run.py 28 q1_conversion_funnel
cd "Day28 - Analytics Patterns" && python -m pytest -v
```

<details>
<summary>💡 Hints</summary>

* `q3` and `q4` share the same two CTEs: write them once in `q3`, then copy.
* `q4`: start from the cohort table and `LEFT JOIN` the activity with `month_offset BETWEEN 1 AND 3` in the `ON`, so cohorts with zero returners still appear.
* `q7`: the first row where the running total reaches 80% gives the answer: `MIN(rn)` with `WHERE running >= 0.8 * grand_total`.

</details>

## Stretch goals ⭐

1. Draw the cohort table from `q3` as a heatmap in Excel or with Python (matplotlib).
2. Compute the median time between view and purchase for the same customer and product.

## Self-check questions

* Why must the funnel count **distinct users**, not events?
* Why does RFM use quintiles (`NTILE(5)`) instead of fixed thresholds?
