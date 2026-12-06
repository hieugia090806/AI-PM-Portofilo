# Day 12: Data Cleaning 🧽

> **Phase 2: pandas Foundations** · ⏱️ 60 minutes

## What you will learn

Real data is messy, and data scientists famously spend most of their time cleaning it. `data/customers_raw.csv` is a sloppy export of VinaShop's customers:

```
customer_id,first_name,last_name,email,phone,city,signup_date,birth_year
1,dung ,Vo, dung.vo1@gmail.com,0999 869 879,Ha Noi ,03/01/2024,1977.0
45,ha ,Le,ha.le45@yahoo.com,0969780438,Ha Noi,2025-07-09,
```

Extra spaces, random capitals, `N/A` and `unknown` instead of blanks, phones written three different ways, two date formats, `1977.0` as a year, and duplicate rows. You will clean it, and the tests compare your result with the **original clean data**, so you know you got it exactly right.

## Concepts

| Problem | Tool |
|---------|------|
| Fake missing markers | `pd.read_csv(..., na_values=["N/A", "unknown", ""])` |
| Spaces and capitals | `s.str.strip()`, `.str.lower()`, `.str.title()` |
| Remove characters | `s.str.replace(r"\D", "", regex=True)` (`\D` = not a digit) |
| Keep only valid values | `s.where(condition)` (others become NaN) |
| Several date formats | `pd.to_datetime(s, format=..., errors="coerce")` twice, then `.fillna` |
| Numbers stored as text | `pd.to_numeric(s, errors="coerce")` |
| Integers with missing values | nullable dtype `"Int64"` (capital I) |
| Duplicates | `df.drop_duplicates(subset="customer_id")` |
| Missing values | `df.isna().sum()`, `df.dropna()`, `df.fillna(value)` |

## Your tasks (in `cleaning.py`)

1. `load_raw(path)`: everything as text, fake markers as NaN.
2. `clean_names(s)` 3. `clean_email(s)` 4. `clean_phone(s)`
5. `parse_mixed_dates(s)` 6. `clean_birth_year(s)`
7. `clean_customers(path)`: the full pipeline. Your output must match `customers.csv` exactly.
8. `quality_report(raw, clean)`: what changed (always report this to your team!).

## How to check your work

```bash
cd "Day12 - Data Cleaning"
python -m pytest -v
```

<details>
<summary>💡 Hints</summary>

* Phone: after removing non-digits, `'+84912345678'` is `'84912345678'`: replace the leading `84` with `0`.
* `df.assign(col=func(df["col"]), ...)` cleans several columns in one readable step.

</details>

## Stretch goals ⭐

1. Flag suspicious birth years (before 1920 or after 2015) instead of trusting them.
2. Write the cleaned data to `customers_clean.csv` and the quality report to JSON.

## Self-check questions

* Why is it dangerous to silently drop rows with missing values before training a model?
* Why do we need the `Int64` dtype instead of plain `int` for `birth_year`?
