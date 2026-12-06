"""Tests for Day 02. Run: python -m pytest -v"""
import numpy as np
import pytest

import indexing as m
from checker import Expected

E = Expected(__file__)


@pytest.fixture
def temps():
    rng = np.random.default_rng(2)
    hours = np.arange(24)
    base = 28 + 4 * np.sin((hours - 9) / 24 * 2 * np.pi)
    return (base + rng.normal(0, 1, (7, 24))).round(1)


def test_day_and_hour(temps):
    E.check("day_temps", m.day_temps(temps, 3))
    E.check("hour_temps", m.hour_temps(temps, 14))


def test_afternoons(temps):
    a = m.afternoons(temps)
    assert a.shape == (7, 6)
    E.check("afternoons", a)


def test_weekend(temps):
    assert m.weekend(temps).shape == (2, 24)
    E.check("weekend", m.weekend(temps))


def test_corners():
    grid = np.arange(12).reshape(3, 4)
    assert m.corners(grid).tolist() == [0, 3, 8, 11]


def test_hot_readings(temps):
    hot = m.hot_readings(temps, 31.5)
    assert hot.ndim == 1 and (hot > 31.5).all()
    E.check("hot_readings", hot)


def test_hot_hours_per_day(temps):
    E.check("hot_hours_per_day", m.hot_hours_per_day(temps, 30))


def test_capped_does_not_modify_input(temps):
    before = temps.copy()
    out = m.capped(temps, 30)
    assert out.max() <= 30
    np.testing.assert_array_equal(temps, before)
    E.check("capped", out)


def test_pick_days(temps):
    E.check("pick_days", m.pick_days(temps, [6, 0, 3]))
