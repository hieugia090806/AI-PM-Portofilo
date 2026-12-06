"""Tests for Day 19. Run: python -m pytest -v"""
import pandas as pd
import pytest

import timeseries as m
from checker import Expected
from vinashop import path

E = Expected(__file__)


@pytest.fixture(scope="module")
def raw():
    return pd.read_csv(path("air_quality_hcm.csv"), parse_dates=["timestamp"]).set_index("timestamp").sort_index()


@pytest.fixture(scope="module")
def hourly(raw):
    # built independently of your code so every test runs on its own
    clean = raw.assign(pm25=raw["pm25"].mask(raw["pm25"] > 500))
    return clean.asfreq("h").interpolate(method="time").round(1)


def test_load_air():
    df = m.load_air(path("air_quality_hcm.csv"))
    assert isinstance(df.index, pd.DatetimeIndex) and df.index.is_monotonic_increasing
    assert list(df.columns) == ["pm25", "temperature_c"]


def test_remove_glitches(raw):
    out = m.remove_glitches(raw)
    assert out["pm25"].max() < 500 and out["pm25"].isna().sum() == raw["pm25"].isna().sum() + 4
    assert raw["pm25"].max() == 999.0, "the input must not change"


def test_complete_hours(raw, hourly):
    out = m.complete_hours(m.remove_glitches(raw))
    assert len(out) == 90 * 24 and not out.isna().any().any()
    E.check("complete_hours_sample", out.iloc[::200])


def test_daily_summary(hourly):
    d = m.daily_summary(hourly)
    assert list(d.columns) == ["pm25_mean", "pm25_max"] and len(d) == 90
    E.check("daily_summary", d)


def test_rolling(hourly):
    r = m.rolling_24h(hourly)
    assert r.name == "pm25_24h" and len(r) == len(hourly)
    E.check("rolling_sample", r.iloc[::150])


def test_hourly_profile(hourly):
    p = m.hourly_profile(hourly)
    assert len(p) == 24 and p.index.name == "hour"
    E.check("hourly_profile", p)


def test_unhealthy_days(hourly):
    E.check("unhealthy_days", m.unhealthy_days(m.daily_summary(hourly)))


def test_monthly_change(hourly):
    out = m.monthly_change(hourly)
    assert len(out) == 3 and pd.isna(out["change_pct"].iloc[0])
    E.check("monthly_change", out)


def test_weekday_vs_weekend(hourly):
    w = m.weekday_vs_weekend(hourly)
    assert w["weekday"] > w["weekend"], "traffic makes weekdays dirtier"
    E.check("weekday_vs_weekend", w)
