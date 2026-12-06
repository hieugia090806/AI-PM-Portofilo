# Day 19: Time Series 🌫️

> **Phase 3: Applied pandas** · ⏱️ 60 minutes

## What you will learn

Time series are everywhere: sales per day, sensor readings, website traffic, stock prices. Today's data is **hourly PM2.5 air pollution in Ho Chi Minh City** for January to March 2026, with realistic problems: missing hours, missing readings and sensor glitches (`999.0`).

## Concepts

| Concept | Example |
|---------|---------|
| Datetime index | `df.set_index("timestamp")` unlocks time features |
| Select by date | `df.loc["2026-02"]`, `df.loc["2026-02-01":"2026-02-07"]` |
| Hide bad values | `s.mask(s > 500)` (NaN where the condition is true) |
| Regular frequency | `df.asfreq("h")` inserts the missing hours as NaN |
| Fill gaps | `df.interpolate(method="time")` |
| Change frequency | `df.resample("D").mean()`, `"MS"` (month start), `"W"` |
| Rolling windows | `s.rolling("24h").mean()` (time-based) or `s.rolling(24).mean()` (row-based) |
| Lags and changes | `s.shift(1)`, `s.diff()`, `s.pct_change()` |
| Seasonality | `s.groupby(s.index.hour).mean()` |

### SQL ↔ pandas

| SQL | pandas |
|-----|--------|
| calendar CTE + LEFT JOIN (SQL Day 23) | `asfreq("h")` |
| `AVG(x) OVER (ORDER BY t ROWS BETWEEN 23 PRECEDING AND CURRENT ROW)` (SQL Day 22) | `s.rolling(24).mean()` |
| `GROUP BY strftime('%Y-%m-%d', t)` | `s.resample("D")` |

## Your tasks (in `timeseries.py`)

1. `load_air` 2. `remove_glitches` 3. `complete_hours` (2,160 hours, no gaps) 4. `daily_summary`
5. `rolling_24h` 6. `hourly_profile` (rush hours!) 7. `unhealthy_days` 8. `monthly_change` 9. `weekday_vs_weekend`

## How to check your work

```bash
cd "Day19 - Time Series"
python -m pytest -v
```

<details>
<summary>💡 Hints</summary>

* Order matters: remove glitches **before** interpolating, or `999` spreads into neighbouring hours.
* `daily.index[mask].strftime("%Y-%m-%d").tolist()` turns dates into strings.

</details>

## Stretch goals ⭐

1. Plot raw vs 24h rolling PM2.5 for February.
2. Build lag features (`shift(1)`, `shift(24)`) and check their correlation with the current value: the first step of a forecasting model.

## Self-check questions

* What is the difference between `rolling(24)` and `rolling("24h")` when hours are missing?
* Why is interpolation acceptable for a few missing hours but not for a missing week?
