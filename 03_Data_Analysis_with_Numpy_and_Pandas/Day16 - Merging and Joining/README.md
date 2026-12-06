# Day 16: Merging and Joining 🔗

> **Phase 2: pandas Foundations** · ⏱️ 45 to 60 minutes

## What you will learn

`pd.merge` is pandas' `JOIN`. Everything you learned in SQL Days 11 to 13 carries over: inner and left joins, anti-joins, chains of joins and the fan-out trap. pandas adds two safety nets: `indicator=True` and `validate=`.

## Concepts

| Concept | Example |
|---------|---------|
| Inner join | `orders.merge(customers, on="customer_id")` |
| Left join | `how="left"` (also `"right"`, `"outer"`) |
| Different key names | `left_on="cust_id", right_on="customer_id"` |
| Same column names | rename first, or `suffixes=("_order", "_customer")` |
| See where rows came from | `indicator=True` adds `_merge`: `both`, `left_only`, `right_only` |
| Check relationships | `validate="many_to_one"` raises if the right side has duplicate keys |
| Stack tables | `pd.concat([df1, df2], ignore_index=True)` (SQL `UNION ALL`) |

### SQL ↔ pandas

| SQL | pandas |
|-----|--------|
| `FROM o JOIN c ON c.id = o.customer_id` | `o.merge(c, left_on="customer_id", right_on="id")` |
| `LEFT JOIN ... WHERE o.id IS NULL` (anti-join) | `merge(..., how="left", indicator=True)` then `_merge == "left_only"` |
| `UNION ALL` | `pd.concat([...])` |

⚠️ **Fan-out:** merging payments with order_items repeats each payment once per order line, so summing `amount` afterwards inflates revenue. `fan_out_demo` measures by how much.

## Your tasks (in `merging.py`)

1. `orders_with_customer` 2. `products_with_category` (column name clash) 3. `customers_without_orders` (anti-join)
4. `revenue_by_region` (4-table chain) 5. `items_with_products` (`validate`) 6. `stack_monthly_files` (`concat`)
7. `fan_out_demo`

## How to check your work

```bash
cd "Day16 - Merging and Joining"
python -m pytest -v
```

<details>
<summary>💡 Hints</summary>

* Select only the columns you need **before** merging: smaller, faster, fewer name clashes.
* For the anti-join, de-duplicate the right side's keys first (`orders[["customer_id"]].drop_duplicates()`).

</details>

## Stretch goals ⭐

1. Rebuild SQL Day 13's `q5_top_customers` in pandas and compare the numbers.
2. Merge products and order_items with `how="outer", indicator=True`: which products were never sold?

## Self-check questions

* What does `validate="one_to_one"` protect you from?
* After a merge, how do you quickly check whether rows were duplicated?
