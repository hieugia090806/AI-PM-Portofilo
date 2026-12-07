"""Tests for Day 08. Run: python -m pytest -v"""
import inspect

import numpy as np
import pytest

import orthogonal as m
from checker import Expected

E = Expected(__file__)


def test_projection():
    np.testing.assert_allclose(m.project_onto([2, 3], [1, 0]), [2, 0])
    np.testing.assert_allclose(m.project_onto([1, 1], [2, 2]), [1, 1])
    r = m.remove_direction([3.0, 4.0, 5.0], [1.0, 2.0, 0.0])
    assert r @ np.array([1.0, 2.0, 0.0]) == pytest.approx(0)


def test_gram_schmidt():
    A = np.array([[1.0, 1, 0], [1, 0, 1], [0, 1, 1], [1, 1, 1]])
    Q = m.gram_schmidt(A)
    assert m.is_orthonormal(Q)
    np.testing.assert_allclose(Q @ Q.T @ A, A, atol=1e-10)        # same column space
    E.check("Q", Q)
    with pytest.raises(ValueError):
        m.gram_schmidt(np.array([[1.0, 2.0], [2.0, 4.0]]))


def test_is_orthonormal():
    assert m.is_orthonormal(np.eye(3))
    assert not m.is_orthonormal(np.array([[1.0, 1.0], [0.0, 1.0]]))
    assert not m.is_orthonormal(np.array([[2.0, 0.0], [0.0, 1.0]]))


def test_qr():
    rng = np.random.default_rng(8)
    A = rng.normal(size=(6, 3))
    Q, R = m.qr_decompose(A)
    np.testing.assert_allclose(Q @ R, A, atol=1e-10)
    np.testing.assert_allclose(R, np.triu(R))
    assert "np.linalg.qr" not in inspect.getsource(m.qr_decompose)


def test_least_squares_qr():
    rng = np.random.default_rng(8)
    A, b = rng.normal(size=(30, 4)), rng.normal(size=30)
    np.testing.assert_allclose(m.least_squares_qr(A, b), np.linalg.lstsq(A, b, rcond=None)[0])


def test_debias():
    clean = m.debias(m.EMBEDDINGS, m.WORDS)
    g = m.EMBEDDINGS[0] - m.EMBEDDINGS[1]
    np.testing.assert_allclose(clean @ g, 0, atol=1e-12)
    assert m.EMBEDDINGS[4] @ g != 0                                  # original untouched
    E.check("debiased", clean)
