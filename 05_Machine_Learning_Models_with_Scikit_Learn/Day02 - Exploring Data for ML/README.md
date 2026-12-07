# Day 02: Exploring Data for ML 🏙️

> **Phase 1: Foundations** · ⏱️ 45 to 60 minutes

## What you will learn

Before any model, look at the data with a modeller's eyes: what is missing, which columns are numbers and which are categories, how the target is distributed, which features move with it, and which rows are simply wrong. Then make a **test set that represents the whole price range**. You work with 2,000 apartment listings in Ho Chi Minh City; this dataset carries you through the whole regression phase.

## Concepts

| Question | Tool |
|----------|------|
| What is missing? | `df.isna().mean()` |
| Numbers or categories? | `select_dtypes(include="number")` versus everything else |
| Is the target skewed? | mean far above median, `skew() > 1` → consider `log` |
| Which features matter? | correlation of each numeric column with the target |
| Data entry errors? | IQR rule: outside `[Q1 − k·IQR, Q3 + k·IQR]` |
| Representative test set | bin the target with `pd.qcut`, then `train_test_split(..., stratify=bins)` |

Why stratify a regression split? With a plain random split you could, by bad luck, put most luxury apartments in the test set, and your error estimate would lie.

## Reading from your library 📚

* **HOML**, Ch. 2 *End to End Machine Learning Project* (look at the big picture, get the data, explore and visualise, the stratified split on income categories).
* **DMLS** (Designing Machine Learning Systems, Huyen), Ch. 4 *Training Data* (sampling and why your split matters).

## Your tasks (in `eda_ml.py`)

1. `missing_report(df)`: fraction missing per column, only columns with missing values, largest first
2. `feature_types(df, target, drop)`: `(numeric_columns, categorical_columns)` excluding the target and the `drop` columns
3. `target_summary(y)`: dict with `mean`, `median`, `skew`
4. `correlations_with_target(df, target, drop)`: Pearson correlation of each numeric feature with the target, sorted by absolute value
5. `iqr_outliers(s, k)`: boolean mask
6. `stratified_split(df, target, test_size, bins, seed)`: `(train, test)` DataFrames

## How to check your work

```bash
cd "Day02 - Exploring Data for ML"
python -m pytest -v
python eda_ml.py
```

<details>
<summary>💡 Hints</summary>

* Categorical columns are "not numeric": `df.select_dtypes(exclude="number")`. (In pandas 3 text columns have the new `str` dtype, so do not rely on `include="object"`.)
* Sort by absolute value: `corr.reindex(corr.abs().sort_values(ascending=False).index)`.
* `iqr_outliers` on the price per m² finds the data entry errors much better than on the raw price. Why? With `k = 3` it also flags a few genuine luxury flats in District 1; `k = 5` isolates the 8 real errors. Always look at what you flag before deleting it.

</details>

## Stretch goals ⭐

1. Plot histograms of `price_billion` and `np.log(price_billion)`. Which one looks closer to a bell curve?
2. Make a scatter plot of `area_m2` against price coloured by `district`.

## Self-check questions

* Why should you explore only the **training** set once it exists?
* A feature has correlation 0 with the target. Can it still be useful to a model? (Think of a U shape.)
