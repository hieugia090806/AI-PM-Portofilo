"""Tests for Day 24. Run: python -m pytest -v"""
import numpy as np
import pytest

import ab_testing as m
from checker import Expected

E = Expected(__file__)


def test_normal_cdf():
    assert m.normal_cdf(0) == pytest.approx(0.5)
    assert m.normal_cdf(1.959964) == pytest.approx(0.975, abs=1e-6)


def test_ztest():
    z, p = m.two_proportion_ztest(500, 10_000, 560, 10_000)
    assert z > 0
    assert 0.05 < p < 0.07
    z0, p0 = m.two_proportion_ztest(100, 1000, 100, 1000)
    assert z0 == 0 and p0 == pytest.approx(1)
    E.check("ztest", [z, p])


def test_permutation_test():
    rng = np.random.default_rng(24)
    same_a, same_b = rng.normal(0, 1, 60), rng.normal(0, 1, 60)
    diff_a, diff_b = rng.normal(0, 1, 60), rng.normal(1, 1, 60)
    p_same = m.permutation_test(same_a, same_b, 2000, seed=1)
    p_diff = m.permutation_test(diff_a, diff_b, 2000, seed=1)
    assert p_same > 0.05
    assert p_diff < 0.01
    E.check("p_same", p_same)


def test_bootstrap_ci():
    x = np.random.default_rng(3).normal(50, 10, 400)
    lo, hi = m.bootstrap_ci(x, n_boot=3000, seed=4)
    assert lo < x.mean() < hi
    assert hi - lo == pytest.approx(2 * 1.96 * x.std(ddof=1) / 20, rel=0.15)
    lo_m, hi_m = m.bootstrap_ci(x, stat=np.median, n_boot=500, seed=4)
    assert lo_m < np.median(x) < hi_m


def test_sample_size():
    n = m.sample_size(0.05, 0.056)
    assert isinstance(n, int)
    assert 20_000 < n < 25_000
    assert m.sample_size(0.05, 0.10) < n                       # bigger effects need fewer users
    E.check("n", n)


def test_decide():
    assert m.decide(0.01) == "significant"
    assert m.decide(0.05) == "not significant"
    assert m.decide(0.08, alpha=0.1) == "significant"
