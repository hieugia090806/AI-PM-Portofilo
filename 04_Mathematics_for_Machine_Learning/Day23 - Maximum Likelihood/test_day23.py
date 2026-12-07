"""Tests for Day 23. Run: python -m pytest -v"""
import math

import numpy as np
import pytest

import mle as m
from checker import Expected

E = Expected(__file__)

RNG = np.random.default_rng(23)
HEIGHTS = RNG.normal(165, 7, 300)
VISITS = RNG.poisson(7.3, 500)


def test_normal_log_likelihood():
    assert m.normal_log_likelihood([0.0], 0, 1) == pytest.approx(-0.5 * math.log(2 * math.pi))
    mu, sigma = m.normal_mle(HEIGHTS)
    best = m.normal_log_likelihood(HEIGHTS, mu, sigma)
    for dmu, dsig in [(0.5, 0), (-0.5, 0), (0, 0.5), (0, -0.5)]:
        assert m.normal_log_likelihood(HEIGHTS, mu + dmu, sigma + dsig) < best
    E.check("normal_mle", [mu, sigma])


def test_bernoulli_and_bce():
    y = np.array([1, 0, 1, 1])
    p_hat = y.mean()
    assert m.bernoulli_log_likelihood(y, p_hat) > m.bernoulli_log_likelihood(y, 0.5)
    assert m.binary_cross_entropy(y, p_hat) == pytest.approx(-m.bernoulli_log_likelihood(y, p_hat) / 4)
    assert m.binary_cross_entropy([1, 0], [1.0, 0.0]) == pytest.approx(0, abs=1e-9)   # clipped, no nan
    assert m.binary_cross_entropy([1, 0], 0.5) == pytest.approx(math.log(2))


def test_poisson():
    assert m.poisson_log_likelihood([0], 2.0) == pytest.approx(-2)
    assert m.poisson_log_likelihood([3], 2.0) == pytest.approx(math.log(2 ** 3 * math.exp(-2) / 6))


def test_grid_search_finds_mean():
    grid = np.linspace(1, 15, 1401)
    lam = m.grid_search_mle(lambda l: m.poisson_log_likelihood(VISITS, l), grid)
    assert lam == pytest.approx(VISITS.mean(), abs=0.006)
    E.check("lambda", lam)


def test_exponential():
    x = np.random.default_rng(1).exponential(1 / 0.25, 100_000)
    assert m.exponential_mle(x) == pytest.approx(0.25, rel=0.02)
