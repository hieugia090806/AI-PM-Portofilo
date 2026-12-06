# Day 10: Reading and Exploring Data 🔭

> **Phase 2: pandas Foundations** · ⏱️ 45 minutes

## What you will learn

The first 10 minutes with any new dataset: load it correctly, check its shape and types, find missing values, count categories and summarise numbers. This is called **EDA** (Exploratory Data Analysis), and every AI project starts with it.

Today's data is the VinaShop store from the SQL course, exported to CSV in the top folder's `data/` directory. See `data/SCHEMA.md`.

## Concepts

| Concept | Example |
|---------|---------|
| Read a CSV | `pd.read_csv("data/orders.csv")` |
| Parse dates while reading | `parse_dates=["order_date"]` |
| Force a column's type | `dtype={"phone": str}` (otherwise `0912...` becomes the number `912...`!) |
| Read only some columns | `usecols=["name", "price"]` |
| First look | `df.head()`, `df.shape`, `df.info()`, `df.dtypes` |
| Missing values | `df.isna().sum()` |
| Categories | `df["status"].value_counts()`, `normalize=True` for shares |
| Numbers | `df.describe()` |
| Save | `df.to_csv("out.csv", index=False)` |

### SQL ↔ pandas

| SQL | pandas |
|-----|--------|
| `SELECT status, COUNT(*) ... GROUP BY status ORDER BY 2 DESC` | `df["status"].value_counts()` |
| `SELECT MIN(order_date), MAX(order_date)` | `df["order_date"].min(), df["order_date"].max()` |

## Your tasks (in `explore.py`)

1. `read_orders(path)`: with real datetime dates.
2. `read_customers_keep_phone(path)`: keep the leading zero of phone numbers.
3. `read_columns(path, columns)`
4. `missing_report(df)`
5. `status_counts(orders)` and 6. `status_shares(orders)`
7. `price_summary(products)`
8. `date_range_of(orders)`
9. `save_status_report(orders, out_path)`

## How to check your work

```bash
cd "Day10 - Reading and Exploring Data"
python -m pytest -v
python explore.py
```

From any Day you can also load the data the easy way: `from vinashop import load; orders = load("orders")`.

<details>
<summary>💡 Hints</summary>

* `value_counts()` returns a Series whose index is the status. `rename_axis("status").reset_index(name="orders")` turns it into a two-column table.
* `usecols` keeps the file's column order; select `[columns]` afterwards to reorder.

</details>

## Stretch goals ⭐

1. Read `customers.csv` **without** `dtype` and compare the `phone` column. Why is this a classic data bug?
2. Write a function `eda(df)` that prints shape, dtypes, missing values and `describe()` for any DataFrame.

## Self-check questions

* Why is it important to check `df.dtypes` right after loading?
* What does `normalize=True` change in `value_counts`?
