# Day 25: Statistics and Outliers 📉

> **Phase 3: Applied pandas** · ⏱️ 45 minutes

## What you will learn

Payment amounts at VinaShop range from a 95,000 VND novel to a 28 million VND laptop: **heavily skewed** data, like most money data. Today you detect outliers, tame skew, and use the right summary statistic. These steps decide whether a model learns patterns or just chases a few extreme values.

## Concepts

| Concept | Example |
|---------|---------|
| Quantiles | `s.quantile([0.25, 0.5, 0.75])` |
| IQR rule | outlier if below `Q1 - 1.5·IQR` or above `Q3 + 1.5·IQR` (the boxplot rule) |
| z-score rule | outlier if `|x - mean| / std > 3` (assumes roughly normal data) |
| Winsorise | `s.clip(s.quantile(0.05), s.quantile(0.95))` caps extremes instead of deleting them |
| Skewness | `s.skew()` (> 1 is strongly right-skewed) |
| Log transform | `np.log1p(s)` pulls in the long right tail |
| Mean vs median | the median resists outliers; mean > median signals right skew |
| Correlation | `df.corr()` (Pearson); `method="spearman"` for ranks |

⚠️ Do not delete outliers blindly: a 28 million VND order is real and important! Decide per use case: investigate, cap, transform or keep.

## Your tasks (in `stats_outliers.py`)

1. `iqr_bounds` 2. `iqr_outliers` 3. `zscore_outliers` 4. `winsorize` 5. `skew_before_after_log`
6. `amount_by_channel` 7. `price_correlations` 8. `compare_mean_median`

## How to check your work

```bash
cd "Day25 - Statistics and Outliers"
python -m pytest -v
```

<details>
<summary>💡 Hints</summary>

* `s.quantile([0.25, 0.75])` returns two values you can unpack: `q1, q3 = ...`.
* pandas `std()` uses `ddof=1` (sample std) by default, unlike NumPy (Day 04).

</details>

## Stretch goals ⭐

1. Draw a histogram of `amount` and of `np.log1p(amount)` side by side.
2. Compute Spearman correlations and explain why they can differ from Pearson.

## Self-check questions

* Why can the z-score rule miss outliers in very skewed data?
* When would you report the median instead of the mean to a manager?
