"""Tests for Day 03. Run: python -m pytest -v"""
import numpy as np
import pytest

import transforms as m
from checker import Expected

E = Expected(__file__)


def test_rotation():
    np.testing.assert_allclose(m.apply(m.rotation_matrix(90), [[1, 0]]), [[0, 1]], atol=1e-12)
    R = m.rotation_matrix(37)
    np.testing.assert_allclose(R.T @ R, np.eye(2), atol=1e-12)     # rotations keep lengths
    E.check("rot30", m.rotation_matrix(30))


def test_scale_and_shear():
    np.testing.assert_allclose(m.apply(m.scaling_matrix(2, 3), [[1, 1]]), [[2, 3]])
    np.testing.assert_allclose(m.apply(m.shear_matrix(0.5), [[0, 2]]), [[1, 2]])


def test_apply_shape():
    out = m.apply(m.rotation_matrix(45), m.HOUSE)
    assert out.shape == m.HOUSE.shape
    E.check("house_rot45", out)


def test_compose_order_matters():
    R, S = m.rotation_matrix(90), m.scaling_matrix(2, 1)
    p = np.array([[1.0, 0.0]])
    np.testing.assert_allclose(m.apply(m.compose(S, R), p), [[0, 2]], atol=1e-12)   # scale, then rotate
    np.testing.assert_allclose(m.apply(m.compose(R, S), p), [[0, 1]], atol=1e-12)   # rotate, then scale
    np.testing.assert_allclose(m.compose(R), R)


def test_polygon_area_and_determinant():
    assert m.polygon_area(m.HOUSE) == pytest.approx(5)
    M = m.compose(m.shear_matrix(0.7), m.scaling_matrix(3, 0.5), m.rotation_matrix(20))
    assert m.polygon_area(m.apply(M, m.HOUSE)) == pytest.approx(5 * abs(np.linalg.det(M)))


def test_translation():
    T = m.translation_matrix(5, -1)
    np.testing.assert_allclose(m.apply_homogeneous(T, [[0, 0], [1, 2]]), [[5, -1], [6, 1]])
    moved = m.apply_homogeneous(T, m.HOUSE)
    assert m.polygon_area(moved) == pytest.approx(m.polygon_area(m.HOUSE))
