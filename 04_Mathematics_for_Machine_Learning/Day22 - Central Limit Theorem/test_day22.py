"""Tests for Day 22. Run: python -m pytest -v"""
import numpy as np
import pytest

import clt as m
from checker import Expected

E = Expected(__file__)


def test_running_mean():
    np.testing.assert_allclose(m.running_mean([2, 4, 6, 8]), [2, 3, 4, 5])
    x = m.delivery_times(np.random.default_rng(0), 50_000)
    assert m.running_mean(x)[-1] == pytest.approx(30, abs=0.5)


def test_sample_means_follow_clt():
    means = m.sample_means(m.delivery_times, 50, 20_000, seed=22)
    assert means.shape == (20_000,)
    assert means.mean() == pytest.approx(30, abs=0.1)
    assert means.std() == pytest.approx(20 / np.sqrt(50), rel=0.03)
    E.check("first_means", means[:5])


def test_standard_error_and_ci():
    x = np.array([2.0, 4.0, 4.0, 4.0, 5.0, 5.0, 7.0, 9.0])
    assert m.standard_error(x) == pytest.approx(np.std(x, ddof=1) / np.sqrt(8))
    lo, hi = m.confidence_interval(x)
    assert (lo + hi) / 2 == pytest.approx(5)
    assert hi - lo == pytest.approx(2 * 1.96 * m.standard_error(x))


def test_coverage():
    normal = lambda rng, size: rng.normal(10, 3, size)
    assert m.coverage(normal, 10, 100, seed=1) == pytest.approx(0.95, abs=0.01)
    small = m.coverage(m.delivery_times, 30, 5, seed=2)
    large = m.coverage(m.delivery_times, 30, 200, seed=2)
    assert small < large
    E.check("coverage", [small, large])


def test_skewness():
    assert m.skewness([1, 2, 3, 4, 5]) == pytest.approx(0)
    x = m.delivery_times(np.random.default_rng(5), 200_000)
    assert m.skewness(x) == pytest.approx(2, abs=0.1)           # exponential skewness is 2
    s1 = m.skewness(m.sample_means(m.delivery_times, 1, 20_000, seed=3))
    s30 = m.skewness(m.sample_means(m.delivery_times, 30, 20_000, seed=3))
    assert s30 < s1 / 3                                           # averaging removes skew
