# 📊 Data Analysis with NumPy and pandas in 30 Days

A 30 day, project based course that follows [`01_Python_Programming_Language`](../01_Python_Programming_Language) and runs alongside [`02_SQL_Query_Language`](../02_SQL_Query_Language). It goes from your first NumPy array to an end-to-end churn prediction project, using the same **VinaShop** data as the SQL course, so you can solve the same questions with SQL and with pandas and compare.

## How each day works

Every `DayXX` folder contains:

* **`README.md`**: concepts with examples, a SQL ↔ pandas comparison where useful, your tasks, hints, stretch goals and self-check questions.
* **a starter `.py` file**: function skeletons with `TODO` comments. You write the code.
* **`test_dayXX.py`** + **`expected.json`**: grade yourself. When a result differs, the message shows exactly where (shape, column, row, value).

```bash
pip install -r requirements.txt
cd "Day01 - NumPy Arrays 101"
python -m pytest -v          # all green ✅ = day done
python arrays101.py          # most files also run on their own
```

Every test suite was checked against a reference solution on **pandas 2.2 and pandas 3.0**, so a failing test means your code needs another look. Stuck? Read the 💡 Hints first, then ask Claude for a hint rather than the answer.

## One time setup

```bash
python --version                 # Python 3.11 or newer
pip install -r requirements.txt  # numpy, pandas, pytest (tabulate is optional, for Markdown tables)
```

VS Code with the Jupyter extension is great for exploring: create a scratch notebook next to a Day folder and play with the data before writing the functions.

## Roadmap

### Phase 1: NumPy (Days 01 to 08)

| Day | Topic | You learn |
|-----|-------|-----------|
| 01 | NumPy Arrays 101 | creating arrays, dtype, shape, reshape |
| 02 | Indexing and Slicing | slices, boolean masks, fancy indexing, views vs copies |
| 03 | Vectorisation and Broadcasting | no loops: ufuncs, broadcasting, distance matrices |
| 04 | Aggregations and Axes | sum/mean/argmax along axes, cumsum, diff, argsort |
| 05 | Random Numbers and Simulation | seeded generators, Monte Carlo, A/B test, bootstrap |
| 06 | Linear Algebra | linear regression from scratch, cosine similarity |
| 07 | Images as Arrays | grayscale, crop, threshold, blur: image data for CV |
| 08 | NumPy Grade Analytics | 🏁 milestone: NaN handling, WAM, z-scores, ranks |

### Phase 2: pandas Foundations (Days 09 to 18)

| Day | Topic | You learn |
|-----|-------|-----------|
| 09 | Series and DataFrames | index, columns, assign, alignment |
| 10 | Reading and Exploring Data | read_csv, dtypes, missing values, value_counts |
| 11 | Selecting and Filtering | loc, iloc, masks, query, chained assignment trap |
| 12 | Data Cleaning | strings, NaN markers, mixed dates, duplicates, Int64 |
| 13 | Transforming Columns | assign, cut/qcut, map, np.where, np.select |
| 14 | Dates and Times | .dt, Timedelta, business days, date ranges |
| 15 | GroupBy and Aggregation | named agg, transform, filter, unstack |
| 16 | Merging and Joining | merge, anti-join, validate, fan-out |
| 17 | Reshaping Data | pivot_table, melt, crosstab, stack |
| 18 | Sales Report | 🏁 milestone: KPIs, Customer 360, Markdown report |

### Phase 3: Applied pandas (Days 19 to 30)

| Day | Topic | You learn |
|-----|-------|-----------|
| 19 | Time Series | resample, rolling, interpolate (HCMC air quality) |
| 20 | Window Operations | cumcount, shift, rank, top N per group, NTILE |
| 21 | Text Data | .str, regex, extract, JSON columns |
| 22 | Categoricals and Memory | category dtype, ordered categories, downcasting |
| 23 | Method Chaining | pipe, assign with lambdas, readable pipelines |
| 24 | Data Validation | automatic quality checks before modelling |
| 25 | Statistics and Outliers | IQR, z-scores, skew, log transform, correlation |
| 26 | Feature Engineering | RFM, one-hot, scaling, hash split, leakage |
| 27 | Model Evaluation | confusion matrix, precision/recall, ROC/AUC, calibration |
| 28 | Performance | vectorised vs apply vs loops, eval, chunked reading |
| 29 | SQL and pandas Together | to_sql, read_sql_query, placeholders |
| 30 | Capstone Churn Project | 🎓 time-split labels, features, NumPy logistic regression, report |

## Folder notes

* `data/`: all CSV files (see `data/README.md`).
* `vinashop.py`: `load("orders")` returns a DataFrame with dates parsed.
* `checker.py`: compares your results with `expected.json` (no need to edit).
* `pytest.ini`: lets every day's tests import the helpers above.
