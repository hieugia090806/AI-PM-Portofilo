"""Day 19: Time series with hourly air quality data from Ho Chi Minh City (PM2.5 in µg/m³), Q1 2026.

The raw file has missing hours, missing readings and a few sensor glitches (999.0).
Fill in every TODO, then run: python -m pytest -v
"""
import pandas as pd

GLITCH_LIMIT = 500        # PM2.5 readings above this are sensor errors


def load_air(path):
    """Read the CSV with timestamp parsed, set it as the index (sorted)."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def remove_glitches(df):
    """A copy where pm25 values above GLITCH_LIMIT become NaN (use .mask)."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def complete_hours(df):
    """Make the index a complete hourly range (asfreq('h')), then fill gaps in both columns by time
    interpolation (interpolate(method='time')), rounded to 1 decimal."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def daily_summary(hourly):
    """Daily pm25 mean (rounded to 1) and max, columns pm25_mean and pm25_max (resample('D'))."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def rolling_24h(hourly):
    """24-hour rolling mean of pm25 using a TIME window ('24h'), rounded to 1, as a Series named pm25_24h."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def hourly_profile(hourly):
    """Average pm25 for each hour of the day 0..23, rounded to 1 (groupby index.hour). Index name 'hour'."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def unhealthy_days(daily, threshold=50):
    """Dates (as 'YYYY-MM-DD' strings) whose pm25_mean is above threshold."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def monthly_change(hourly):
    """Monthly mean pm25 (resample('MS'), month start labels) rounded to 1 and its % change vs the previous
    month (pct_change * 100, rounded to 1). Columns pm25_mean and change_pct."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def weekday_vs_weekend(hourly):
    """{'weekday': mean pm25 Monday-Friday, 'weekend': mean pm25 Saturday-Sunday}, each rounded to 1."""
    # TODO
    raise NotImplementedError("TODO: implement this")


if __name__ == "__main__":
    import sys
    from pathlib import Path as _Path
    sys.path.insert(0, str(_Path(__file__).resolve().parents[1]))   # find vinashop.py in the top folder
    from vinashop import path
    h = complete_hours(remove_glitches(load_air(path("air_quality_hcm.csv"))))
    print(daily_summary(h).head(), hourly_profile(h), sep="\n\n")
