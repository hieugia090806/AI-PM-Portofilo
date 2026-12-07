"""Tests for Day 05. Run: python -m pytest -v"""
import inspect

import numpy as np
import pytest

import systems as m
from checker import Expected

E = Expected(__file__)


def test_gaussian_elimination_matches_numpy():
    rng = np.random.default_rng(5)
    A, b = rng.normal(size=(5, 5)), rng.normal(size=5)
    np.testing.assert_allclose(m.gaussian_elimination(A, b), np.linalg.solve(A, b))
    assert "linalg" not in inspect.getsource(m.gaussian_elimination).split('"""')[-1]


def test_needs_pivoting():
    A = np.array([[0.0, 1.0], [1.0, 1.0]])          # zero in the top left corner
    np.testing.assert_allclose(m.gaussian_elimination(A, [2, 3]), [1, 2])


def test_singular_raises():
    with pytest.raises(ValueError):
        m.gaussian_elimination([[1, 2], [2, 4]], [3, 6])


def test_classify():
    assert m.classify_system([[1, 1], [1, -1]], [2, 0]) == "unique"
    assert m.classify_system([[1, 1], [2, 2]], [2, 4]) == "infinite"
    assert m.classify_system([[1, 1], [2, 2]], [2, 5]) == "none"
    assert m.classify_system([[1, 0], [0, 1], [1, 1]], [1, 2, 4]) == "none"


def test_residual():
    A, b = np.array([[2.0, 0], [0, 4]]), np.array([2.0, 4])
    assert m.residual_norm(A, np.array([1.0, 1]), b) == pytest.approx(0)
    assert m.residual_norm(A, np.array([0.0, 0]), b) == pytest.approx(np.sqrt(20))


def test_blend():
    kg = m.blend_amounts([180_000, 250_000, 400_000], [22, 12, 14], 10, 2_500_000, 160)
    assert kg.sum() == pytest.approx(10)
    assert kg @ [180_000, 250_000, 400_000] == pytest.approx(2_500_000)
    E.check("blend", kg)


def test_hilbert_and_conditioning():
    np.testing.assert_allclose(m.hilbert(3), [[1, 1 / 2, 1 / 3], [1 / 2, 1 / 3, 1 / 4], [1 / 3, 1 / 4, 1 / 5]])
    assert m.digits_lost(np.eye(4)) == pytest.approx(0)
    assert m.digits_lost(m.hilbert(10)) > 12
    E.check("digits_lost_h5", m.digits_lost(m.hilbert(5)))
