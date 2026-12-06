"""Tests for Day 08. Run: python -m pytest -v"""
import numpy as np
import pytest

import grade_analytics as m
from checker import Expected

E = Expected(__file__)
CREDITS = np.array([12.5, 12.5, 25.0, 12.5, 12.5])


@pytest.fixture
def scores():
    rng = np.random.default_rng(8)
    ability = rng.normal(66, 10, (40, 1))
    difficulty = np.array([0, -4, 3, -8, 5])
    s = np.clip(ability + difficulty + rng.normal(0, 7, (40, 5)), 0, 100).round(1)
    s[rng.choice(40, 6, replace=False), rng.choice(5, 6)] = np.nan
    return s


def test_missing_count(scores):
    E.check("missing_count", m.missing_count_per_unit(scores))


def test_fill_with_unit_mean(scores):
    before = scores.copy()
    filled = m.fill_with_unit_mean(scores)
    assert not np.isnan(filled).any()
    np.testing.assert_array_equal(np.isnan(scores), np.isnan(before))
    E.check("fill_with_unit_mean", filled)


def test_weighted_average(scores):
    wam = m.weighted_average(scores, CREDITS)
    assert wam.shape == (40,) and not np.isnan(wam).any()
    small = np.array([[80, 60, np.nan, 70, 50]])
    assert m.weighted_average(small, CREDITS)[0] == pytest.approx(65.0)
    E.check("wam", wam)


def test_z_scores(scores):
    z = m.z_scores(scores)
    np.testing.assert_allclose(np.nanmean(z, axis=0), 0, atol=0.01)
    E.check("z_scores", z)


def test_letter_grades():
    out = m.letter_grades(np.array([95, 80, 79.99, 70, 65, 50, 49.9, 0]))
    assert out.tolist() == ["HD", "HD", "D", "D", "C", "P", "N", "N"]


def test_ranks(scores):
    wam = m.weighted_average(scores, CREDITS)
    r = m.ranks(wam)
    assert sorted(r.tolist()) == list(range(1, 41))
    assert r[np.argmax(wam)] == 1
    E.check("ranks", r)


def test_grade_distribution(scores):
    d = m.grade_distribution(m.weighted_average(scores, CREDITS))
    assert d.sum() == 40
    E.check("grade_distribution", d)


def test_pass_rate(scores):
    E.check("pass_rate_per_unit", m.pass_rate_per_unit(scores))


def test_percentile_report(scores):
    E.check("percentile_report", m.percentile_report(m.weighted_average(scores, CREDITS)))
