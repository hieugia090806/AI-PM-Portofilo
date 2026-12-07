"""Tests for Day 07. Run: python -m pytest -v"""
import numpy as np
import pytest

import eigen as m
from checker import Expected

E = Expected(__file__)

SYM = np.array([[4.0, 1.0, 0.0], [1.0, 3.0, 1.0], [0.0, 1.0, 2.0]])


def test_power_iteration():
    lam, v = m.power_iteration(SYM)
    vals, vecs = np.linalg.eigh(SYM)
    assert lam == pytest.approx(vals[-1])
    assert np.linalg.norm(v) == pytest.approx(1)
    assert v[np.argmax(np.abs(v))] > 0
    np.testing.assert_allclose(np.abs(v), np.abs(vecs[:, -1]), atol=1e-8)
    E.check("dominant", [lam, v])


def test_rayleigh_and_is_eigenpair():
    assert m.rayleigh_quotient(np.diag([2.0, 5.0]), np.array([0.0, 3.0])) == pytest.approx(5)
    assert m.is_eigenpair(np.diag([2.0, 5.0]), 5, [0, 1])
    assert not m.is_eigenpair(np.diag([2.0, 5.0]), 5, [1, 1])
    assert not m.is_eigenpair(np.diag([2.0, 5.0]), 0, [0, 0])


def test_link_matrix():
    M = m.link_matrix([(0, 1), (0, 2), (1, 2)], 3)          # page 2 has no outgoing links
    np.testing.assert_allclose(M, [[0, 0, 1 / 3], [0.5, 0, 1 / 3], [0.5, 1, 1 / 3]])
    np.testing.assert_allclose(m.link_matrix(m.LINKS, 6).sum(axis=0), 1)


def test_pagerank():
    r = m.pagerank(m.LINKS, len(m.PAGES))
    assert r.sum() == pytest.approx(1)
    G = 0.85 * m.link_matrix(m.LINKS, 6) + 0.15 / 6
    np.testing.assert_allclose(G @ r, r, atol=1e-10)
    E.check("pagerank", r)


def test_ranking():
    assert m.ranking([0.1, 0.5, 0.2], ["a", "b", "c"]) == ["b", "c", "a"]
    E.check("site_ranking", m.ranking(m.pagerank(m.LINKS, 6), m.PAGES))
