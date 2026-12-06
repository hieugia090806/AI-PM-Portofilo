# Day 29: SQL and pandas Together 🤝

> **Phase 3: Applied pandas** · ⏱️ 45 minutes

## What you will learn

In real jobs, data lives in databases and analysis happens in Python. Today you connect your two courses: load DataFrames into a database, run SQL from Python, get results back as DataFrames, and decide **which tool should do which part**.

## Concepts

| Concept | Example |
|---------|---------|
| Connect | `conn = sqlite3.connect("vinashop.db")` (or `":memory:"`) |
| DataFrame → table | `df.to_sql("orders", conn, index=False, if_exists="replace")` |
| Query → DataFrame | `pd.read_sql_query("SELECT ...", conn, params=(...))` |
| Placeholders | `WHERE customer_id = ?` with `params=(11,)` (prevents SQL injection) |
| Other databases | the same code works with PostgreSQL via SQLAlchemy: `create_engine("postgresql://...")` |

### Who does what?

| Let SQL do it | Let pandas do it |
|---------------|------------------|
| filtering and joining huge tables | quick experiments and exploration |
| aggregating before downloading (send 52 rows, not 600,000) | reshaping, plotting, statistics |
| anything that must stay in the database | feature engineering and ML preparation |

A good habit: **aggregate in SQL, analyse in pandas** (task 7).

## Your tasks (in `sql_pandas.py`)

1. `load_tables` 2. `query` 3. `revenue_by_channel_sql` 4. `revenue_by_channel_pandas`: must equal the SQL result exactly
5. `orders_of_customer` (placeholders; a test tries an injection) 6. `save_summary` 7. `heavy_sql_light_pandas`

## How to check your work

```bash
cd "Day29 - SQL and pandas Together"
python -m pytest -v
python sql_pandas.py
```

<details>
<summary>💡 Hints</summary>

* `pd.read_sql_query("SELECT name FROM sqlite_master WHERE type = 'table'", conn)` lists the tables.
* To make two frames comparable: same column names, same order, `reset_index(drop=True)`.

</details>

## Stretch goals ⭐

1. Save everything to a file database `vinashop.db` and open it in DB Browser for SQLite.
2. Rewrite your SQL Day 20 Customer 360 query and read it with `read_sql_query`: compare with your Day 18 pandas version.

## Self-check questions

* Why is downloading a whole table and filtering in pandas a bad idea for big data?
* Why do placeholders (`?`) protect against SQL injection?
