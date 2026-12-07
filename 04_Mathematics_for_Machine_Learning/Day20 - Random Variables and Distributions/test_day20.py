"""Tests for Day 20. Run: python -m pytest -v"""
import math

import numpy as np
import pytest

import distributions as m
from checker import Expected

E = Expected(__file__)


def test_binomial():
    assert m.binomial_pmf(2, 4, 0.5) == pytest.approx(6 / 16)
    assert sum(m.binomial_pmf(k, 10, 0.3) for k in range(11)) == pytest.approx(1)
    ks = np.arange(11)
    pmf = np.array([m.binomial_pmf(k, 10, 0.3) for k in ks])
    assert m.expectation(ks, pmf) == pytest.approx(3)
    assert m.variance(ks, pmf) == pytest.approx(2.1)


def test_binomial_tail():
    assert m.binomial_tail(0, 5, 0.3) == pytest.approx(1)
    assert m.binomial_tail(5, 5, 0.5) == pytest.approx(1 / 32)
    E.check("defects_tail", m.binomial_tail(3, 50, 0.02))


def test_poisson():
    assert m.poisson_pmf(0, 2.0) == pytest.approx(math.exp(-2))
    ks = np.arange(60)
    pmf = np.array([m.poisson_pmf(k, 4.5) for k in ks])
    assert pmf.sum() == pytest.approx(1)
    assert m.expectation(ks, pmf) == pytest.approx(4.5)
    assert m.variance(ks, pmf) == pytest.approx(4.5)


def test_normal():
    assert m.normal_pdf(0.0) == pytest.approx(1 / math.sqrt(2 * math.pi))
    np.testing.assert_allclose(m.normal_pdf(np.array([-1.0, 1.0])), [0.24197072, 0.24197072])
    assert m.normal_cdf(0.0) == pytest.approx(0.5)
    assert m.normal_cdf(1.959964) == pytest.approx(0.975, abs=1e-6)
    assert m.normal_cdf(80, 65, 10) == pytest.approx(m.normal_cdf(1.5))


def test_expectation_variance_die():
    faces, probs = np.arange(1, 7), np.full(6, 1 / 6)
    assert m.expectation(faces, probs) == pytest.approx(3.5)
    assert m.variance(faces, probs) == pytest.approx(35 / 12)


def test_call_centre():
    probs = [m.calls_needing_extra_staff(4.5, c) for c in (4, 6, 8)]
    assert probs[0] > probs[1] > probs[2]
    E.check("overload", probs)
