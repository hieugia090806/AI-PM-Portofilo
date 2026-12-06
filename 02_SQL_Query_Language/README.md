# 🗄️ SQL from Basic to Advanced in 30 Days

A 30 day, project based SQL course that runs **alongside** [`01_Python_Programming_Language`](../01_Python_Programming_Language): 45 minutes of Python, then 45 minutes of SQL each day. Everything runs on **SQLite**, which is built into Python, so there is nothing to install apart from `pytest`.

All days use one realistic practice database, **VinaShop**: a fictional Vietnamese online store with customers, products, orders, payments, reviews, clickstream events and a churn model's predictions. See [`data/SCHEMA.md`](data/SCHEMA.md).

## How each day works

Every `DayXX` folder contains:

* **`README.md`**: the concepts, the task list (with the exact columns and number of rows expected), hints, stretch goals and self-check questions.
* **`queries.sql`**: named blocks (`-- name: q1_...`) with empty space under each task. You write the SQL.
* **`test_dayXX.py`** (+ `expected.json`): runs your queries on a fresh copy of the database and grades them.

```bash
python run.py tables                 # explore the database
python run.py 3 q2_last_name_t       # run one of YOUR queries from Day 03 and see the result
python run.py 3                      # run every query of Day 03
python run.py sql "SELECT COUNT(*) FROM orders"
cd "Day03 - Patterns and NULL"
python -m pytest -v                  # grade the day: all green ✅ = done
```

Every test suite was checked against a reference solution, so a failing test means the query needs another look. Stuck? Read the 💡 Hints, then ask Claude for a hint rather than the answer.

## One time setup

```bash
python --version                     # Python 3.11 or newer
pip install -r requirements.txt
```

Optional but recommended: the **SQLite Viewer** or **SQLTools** extension in VS Code, or [DB Browser for SQLite](https://sqlitebrowser.org), to browse tables visually.

## Roadmap

### Phase 1: Basics (Days 01 to 10)

| Day | Topic | You learn |
|-----|-------|-----------|
| 01 | First Queries | `SELECT`, aliases, arithmetic, `LIMIT` |
| 02 | Filtering with WHERE | comparisons, `AND/OR`, `IN`, `BETWEEN` |
| 03 | Patterns and NULL | `LIKE`, `IS NULL`, `COALESCE`, three-valued logic |
| 04 | Sorting and Distinct | `ORDER BY`, ties, pagination, `DISTINCT` |
| 05 | Expressions and Functions | maths, `ROUND`, text functions, `CAST` |
| 06 | CASE Logic | `CASE WHEN`, `IIF`, binning, custom sort |
| 07 | Working with Dates | `strftime`, `date()`, `julianday` |
| 08 | Aggregate Functions | `COUNT`, `SUM`, `AVG`, `MIN`, `MAX`, `DISTINCT` |
| 09 | GROUP BY and HAVING | groups, filtering groups, query execution order |
| 10 | Sales Dashboard | 🏁 milestone: a management dashboard |

### Phase 2: Intermediate (Days 11 to 20)

| Day | Topic | You learn |
|-----|-------|-----------|
| 11 | INNER JOIN | combining tables, aliases |
| 12 | LEFT JOIN | keeping all rows, anti-joins, the ON vs WHERE trap |
| 13 | Multi-Table Joins | join paths, the fan-out trap |
| 14 | Self Joins and Cross Joins | hierarchies, pairs, grids with zeros |
| 15 | Subqueries | scalar, `IN`, correlated, `EXISTS`, the NOT IN + NULL trap |
| 16 | Set Operations | `UNION (ALL)`, `INTERSECT`, `EXCEPT` |
| 17 | CTEs | `WITH`, step-by-step queries |
| 18 | Creating Tables | DDL, types, constraints, foreign keys |
| 19 | Modifying Data | `INSERT`, `UPDATE`, `DELETE`, upsert |
| 20 | Customer 360 | 🏁 milestone: a full customer report |

### Phase 3: Advanced (Days 21 to 30)

| Day | Topic | You learn |
|-----|-------|-----------|
| 21 | Window Functions Ranking | `ROW_NUMBER`, `RANK`, `NTILE`, top-N per group |
| 22 | Window Functions Analytics | running totals, `LAG/LEAD`, moving averages |
| 23 | Recursive CTEs | trees, org charts, calendars |
| 24 | Views and Indexes | views, indexes, `EXPLAIN QUERY PLAN` |
| 25 | Transactions and Triggers | ACID, `BEGIN/COMMIT/ROLLBACK`, triggers |
| 26 | Normalisation | 1NF to 3NF, cleaning and splitting a messy table |
| 27 | JSON and Semi-Structured Data | `json_extract`, `json_object`, `json_group_array` |
| 28 | Analytics Patterns | funnels, cohort retention, RFM, Pareto |
| 29 | SQL for Machine Learning | feature tables, imputation, scaling, splits, precision/recall |
| 30 | Capstone Python and SQL Pipeline | 🎓 CSV → clean → load → analyse → report |

## SQLite vs PostgreSQL

The SQL you learn here is standard and transfers directly. The few SQLite specific bits (date functions, `SUM(condition)`, JSON function names) are pointed out in each README together with the PostgreSQL version. After Day 30, try running your queries on PostgreSQL.

## Folder notes

* `sqlcheck.py`: grading helpers shared by all days (no need to edit).
* `run.py`: prints the result of your queries as a table.
* `pytest.ini`: lets every day's tests find `sqlcheck.py`.
* `data/shop.sql`: the VinaShop database as SQL (schema + data).
