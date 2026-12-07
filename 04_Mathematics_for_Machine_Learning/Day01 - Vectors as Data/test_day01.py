"""Tests for Day 01. Run: python -m pytest -v"""
import inspect

import numpy as np
import pytest

import vectors as m
from checker import Expected

E = Expected(__file__)


def test_linear_combination():
    out = m.linear_combination(m.SONGS[[0, 2]], [0.7, 0.3])
    assert out.shape == (4,)
    E.check("mood", out)
    np.testing.assert_allclose(m.linear_combination(np.eye(3), [1, 2, 3]), [1, 2, 3])


def test_dot():
    assert m.dot([1, 2, 3], [4, 5, 6]) == pytest.approx(32)
    assert m.dot(m.SONGS[0], m.SONGS[2]) == pytest.approx(np.dot(m.SONGS[0], m.SONGS[2]))
    src = inspect.getsource(m.dot).split('"""')[-1]
    assert "np.dot" not in src and "@" not in src, "implement the dot product yourself"


def test_p_norm():
    v = np.array([3.0, -4.0])
    assert m.p_norm(v) == pytest.approx(5)
    assert m.p_norm(v, 1) == pytest.approx(7)
    assert m.p_norm(v, np.inf) == pytest.approx(4)
    E.check("norms_song0", [m.p_norm(m.SONGS[0], p) for p in (1, 2, 3)])


def test_distances():
    assert m.euclidean_distance([0, 0], [3, 4]) == pytest.approx(5)
    assert m.manhattan_distance([0, 0], [3, -4]) == pytest.approx(7)
    E.check("pop_vs_ballad", [m.euclidean_distance(m.SONGS[0], m.SONGS[2]),
                              m.manhattan_distance(m.SONGS[0], m.SONGS[2])])


def test_unit_vector():
    u = m.unit_vector([3, 4])
    np.testing.assert_allclose(u, [0.6, 0.8])
    assert m.p_norm(m.unit_vector(m.SONGS[3])) == pytest.approx(1)
    with pytest.raises(ValueError):
        m.unit_vector([0, 0, 0])


def test_angle():
    assert m.angle_degrees([1, 0], [0, 1]) == pytest.approx(90)
    assert m.angle_degrees([1, 1], [2, 2]) == pytest.approx(0, abs=1e-5)
    assert m.angle_degrees([1, 0], [-1, 0]) == pytest.approx(180)
    E.check("angle_pop_ballad", m.angle_degrees(m.SONGS[0], m.SONGS[2]))


def test_nearest():
    assert m.nearest(m.SONGS[0], m.SONGS[1:]) == 0          # pop is closest to the other pop song
    assert m.nearest([0.25, 0.3, 0.9, 0.3], m.SONGS) == 2
    assert isinstance(m.nearest(m.SONGS[3], m.SONGS), int)
