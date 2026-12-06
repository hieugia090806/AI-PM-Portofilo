# Day 08: NumPy Grade Analytics 🎓 (Phase 1 milestone)

> **Phase 1: NumPy** · ⏱️ 60 minutes

## What you will build

A grade analytics engine for a class of 40 students across 5 units, using **only NumPy**. It handles missing scores (`np.nan`), computes credit-weighted averages (WAM), standardises scores, assigns Swinburne grades, ranks students and reports pass rates. Everything from Days 01 to 07 comes together.

## Concepts you will combine

| Need | Tool |
|------|------|
| Missing values | `np.nan`, `np.isnan`, `np.nanmean`, `np.nanstd`, `np.nan_to_num` |
| Conditional replace | `np.where(cond, a, b)` |
| Many conditions | `np.select([c1, c2, ...], [v1, v2, ...], default=...)` |
| Weighted sums | matrix product `scores @ credits` |
| Ranking | `np.argsort` (twice, or with an inverse permutation) |
| Binning | `np.histogram(values, bins=[...])` |
| Percentiles | `np.percentile(a, [25, 50, 75, 90])` |

⚠️ `np.nan` spreads: `np.mean([1, np.nan])` is `nan`. Use the `nan*` functions or masks.

## Your tasks (in `grade_analytics.py`)

1. `missing_count_per_unit(scores)`
2. `fill_with_unit_mean(scores)`: simple imputation, without changing the input.
3. `weighted_average(scores, credits)`: WAM that ignores units not attempted.
4. `z_scores(scores)`: standardise each unit (how far above or below the class).
5. `letter_grades(wam)`: HD / D / C / P / N.
6. `ranks(wam)`: 1 = best.
7. `grade_distribution(wam)`: counts of N, P, C, D, HD.
8. `pass_rate_per_unit(scores)`
9. `percentile_report(wam)`

## How to check your work

```bash
cd "Day08 - NumPy Grade Analytics Milestone"
python -m pytest -v
```

<details>
<summary>💡 Hints</summary>

* WAM with missing scores: `mask = ~np.isnan(scores)`; numerator `np.where(mask, scores, 0) @ credits`; denominator `mask @ credits`.
* Ranks from an order: `r = np.empty_like(order); r[order] = np.arange(1, n + 1)`.

</details>

## Stretch goals ⭐

1. Which unit is the hardest? (lowest mean, or lowest pass rate: do they agree?)
2. Correlation between units with `np.corrcoef` (after filling missing values).

## Phase 1 review ✅

You can now create and reshape arrays, index and mask them, compute without loops using broadcasting, aggregate along axes, simulate randomness reproducibly, use linear algebra for a real model, and treat images as data. Tomorrow: **pandas**, which adds labels, mixed types and much more on top of all this.
