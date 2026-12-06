# Day 27: JSON and Semi-Structured Data 🧾

> **Phase 3: Advanced** · ⏱️ 45 minutes

## What you will learn

Clickstream events, API responses, LLM outputs and app logs are often stored as **JSON** inside a text column. Modern databases can read inside it, so you do not need to export everything to Python first.

## Concepts

| Function (SQLite) | Meaning | PostgreSQL equivalent |
|-------------------|---------|-----------------------|
| `json_extract(doc, '$.key')` | read a value | `doc->>'key'` (on `jsonb`) |
| `json_extract(doc, '$.a.b')`, `'$.list[0]'` | nested path, array index | `doc#>>'{a,b}'` |
| `doc ->> '$.key'` | shortcut operator (SQLite 3.38+) | `doc->>'key'` |
| `json_valid(doc)` | is it valid JSON? | cast inside a `try` |
| `json_object('k', v, ...)` | build an object | `json_build_object` |
| `json_group_array(x)` | aggregate rows into a JSON array | `json_agg(x)` |
| `json_each(doc)` | turn an array or object into rows | `jsonb_array_elements` |

`json_extract` returns SQL values (numbers stay numbers), so you can `SUM`, `GROUP BY` and `JOIN` on them.

## Your tasks (in `queries.sql`)

1. **`q1_event_fields`**: For events 1 to 8 show event_id, event_type, device and product_id extracted from properties. Order by event_id.  
   ↳ columns: `event_id, event_type, device, product_id` · rows: 8
2. **`q2_traffic_sources`**: Per traffic source: source, events (count) and customers (distinct customers). Order by events descending.  
   ↳ columns: `source, events, customers` · rows: 4
3. **`q3_purchase_value_by_device`**: For 'purchase' events: device, purchases (count) and revenue (sum of the JSON "value"). Order by revenue descending.  
   ↳ columns: `device, purchases, revenue` · rows: 3
4. **`q4_most_viewed_products`**: Join the JSON product_id to products: product (name) and views (number of 'view' events) for the top 5. Ties: product A to Z.  
   ↳ columns: `product, views` · rows: 5
5. **`q5_customer_profile_json`**: For customers 1 to 5 build customer_id and profile, a JSON object with keys "name" (first + ' ' + last), "city" (city name) and "birth_year" (NULL becomes JSON null). Use json_object. Order by customer_id.  
   ↳ columns: `customer_id, profile` · rows: 5
6. **`q6_products_as_json_array`**: For category 5 (Phones) and 6 (Laptops): category (name) and products, a JSON array of product names sorted A to Z (sort in a subquery, then json_group_array). Order by category.  
   ↳ columns: `category, products` · rows: 2
7. **`q7_invalid_json_check`**: Data quality: one row with total_events, valid_json (rows where json_valid(properties) = 1) and missing_source (rows where the JSON has no "source" key, i.e. json_extract(...) IS NULL).  
   ↳ columns: `total_events, valid_json, missing_source` · rows: 1

## How to check your work

```bash
python run.py 27 q1_event_fields
cd "Day27 - JSON and Semi-Structured Data" && python -m pytest -v
```

<details>
<summary>💡 Hints</summary>

* You can `GROUP BY` an alias of a `json_extract` expression.
* JSON keys are case sensitive: `'$.Device'` returns NULL.

</details>

## Stretch goals ⭐

1. Use `json_each` on the result of `q6` to turn the arrays back into rows.
2. Store a fake LLM response like `{"label": "positive", "score": 0.93}` for each review comment in a new table, then average the score per product.

## Self-check questions

* When is a JSON column a good idea, and when should the fields be real columns instead?
* Why is filtering on a JSON field usually slower than filtering on a normal indexed column?
