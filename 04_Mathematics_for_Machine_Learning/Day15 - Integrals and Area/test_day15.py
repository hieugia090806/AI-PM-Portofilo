"""Tests for Day 15. Run: python -m pytest -v"""
import inspect

import numpy as np
import pytest

import integration as m
from checker import Expected

E = Expected(__file__)


def test_riemann():
    sq = lambda x: x ** 2
    assert m.riemann(sq, 0, 1, 2, "left") == pytest.approx(0.125)
    assert m.riemann(sq, 0, 1, 2, "right") == pytest.approx(0.625)
    assert m.riemann(sq, 0, 1, 2, "mid") == pytest.approx(0.3125)
    with pytest.raises(ValueError):
        m.riemann(sq, 0, 1, 2, "top")


def test_trapezoid_and_simpson():
    assert m.trapezoid(lambda x: 3 * x + 1, 0, 2, 1) == pytest.approx(8)          # exact for lines
    assert m.simpson(lambda x: x ** 3, 0, 2, 2) == pytest.approx(4)               # exact for cubics
    with pytest.raises(ValueError):
        m.simpson(np.sin, 0, 1, 5)


def test_accuracy_order():
    errs = [abs(fn(np.sin, 0, np.pi, 20) - 2) for fn in (lambda *a: m.riemann(*a, "left"), m.trapezoid, m.simpson)]
    assert errs[0] > errs[2] and errs[1] > errs[2]
    assert errs[2] < 1e-5
    E.check("errors_n20", errs)


def test_monte_carlo():
    est = m.monte_carlo(lambda x: np.sqrt(1 - x ** 2), 0, 1, 200_000, seed=1) * 4
    assert est == pytest.approx(np.pi, abs=0.01)
    assert m.monte_carlo(np.sin, 0, np.pi, 1000, seed=3) == m.monte_carlo(np.sin, 0, np.pi, 1000, seed=3)


def test_auc():
    assert m.auc([0, 1], [0, 1]) == pytest.approx(0.5)              # random guessing
    assert m.auc([0, 0, 1], [0, 1, 1]) == pytest.approx(1.0)        # perfect model
    assert m.auc([1, 0, 0.5], [1, 0, 0.5]) == pytest.approx(0.5)    # unsorted input
    src = inspect.getsource(m.auc).split('"""')[-1]
    assert "trapz" not in src and "trapezoid(" not in src
    E.check("churn_auc", m.auc(m.ROC_FPR, m.ROC_TPR))


def test_probability_and_expectation():
    assert m.probability_between(m.normal_pdf, -1.96, 1.96) == pytest.approx(0.95, abs=1e-3)
    assert m.expected_value(lambda x: m.normal_pdf(x, 3.0, 0.5), -5, 11) == pytest.approx(3)
    expo = lambda x: 0.5 * np.exp(-0.5 * x)          # exponential with rate 0.5, mean 2
    assert m.expected_value(expo, 0, 60) == pytest.approx(2, rel=1e-6)
