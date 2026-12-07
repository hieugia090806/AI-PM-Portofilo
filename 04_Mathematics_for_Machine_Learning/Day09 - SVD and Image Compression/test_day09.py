"""Tests for Day 09. Run: python -m pytest -v"""
import numpy as np
import pytest

import svd as m
from checker import Expected

E = Expected(__file__)


def test_low_rank_properties():
    img = m.make_image()
    A5 = m.low_rank(img, 5)
    assert A5.shape == img.shape
    assert np.linalg.matrix_rank(A5) == 5
    np.testing.assert_allclose(m.low_rank(img, min(img.shape)), img, atol=1e-10)


def test_eckart_young():
    img = m.make_image()
    s = np.linalg.svd(img, compute_uv=False)
    for k in (1, 4, 10):
        err2 = np.linalg.norm(img - m.low_rank(img, k)) ** 2
        assert err2 == pytest.approx((s[k:] ** 2).sum(), rel=1e-8)


def test_energy():
    s = np.array([3.0, 2.0, 1.0])
    assert m.energy_kept(s, 1) == pytest.approx(9 / 14)
    assert m.energy_kept(s, 3) == pytest.approx(1)
    assert m.rank_for_energy(s, 0.6) == 1
    assert m.rank_for_energy(s, 13 / 14) == 2
    assert m.rank_for_energy(s, 0.95) == 3


def test_compression_ratio_and_error():
    assert m.compression_ratio((100, 100), 10) == pytest.approx(0.201)
    A = np.eye(2)
    assert m.relative_error(A, A) == 0
    assert m.relative_error(A, np.zeros((2, 2))) == pytest.approx(1)


def test_compress():
    img = m.make_image()
    approx, k = m.compress(img, 0.99)
    s = np.linalg.svd(img, compute_uv=False)
    assert m.energy_kept(s, k) >= 0.99 > m.energy_kept(s, k - 1)
    assert k < 20                                         # a simple picture compresses well
    E.check("k_by_target", [m.compress(img, t)[1] for t in (0.9, 0.99, 0.999)])
    E.check("error_k5", m.relative_error(img, m.low_rank(img, 5)))
