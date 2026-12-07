"""Tests for Day 19. Run: python -m pytest -v"""
import numpy as np
import pytest

import probability as m
from checker import Expected

E = Expected(__file__)


def test_estimate_probability():
    coin = lambda rng, n: rng.integers(0, 2, n)
    p = m.estimate_probability(coin, lambda s: s == 1, n=200_000, seed=1)
    assert p == pytest.approx(0.5, abs=0.005)
    dice = lambda rng, n: rng.integers(1, 7, (n, 2)).sum(axis=1)
    p7 = m.estimate_probability(dice, lambda s: s == 7, seed=19)
    assert p7 == pytest.approx(1 / 6, abs=0.005)
    E.check("p7", p7)


def test_birthday_exact():
    assert m.birthday_exact(1) == 0
    assert m.birthday_exact(23) == pytest.approx(0.5073, abs=1e-4)
    assert m.birthday_exact(366) == pytest.approx(1)


def test_birthday_simulated():
    sim = m.birthday_simulated(23, trials=50_000, seed=3)
    assert sim == pytest.approx(m.birthday_exact(23), abs=0.01)
    E.check("birthday_sim", sim)


def test_joint_and_marginals():
    P = m.joint(m.AD_SURVEY)
    assert P.sum() == pytest.approx(1)
    rows, cols = m.marginals(P)
    np.testing.assert_allclose(rows, [0.15, 0.85])
    np.testing.assert_allclose(cols, [0.3, 0.7])


def test_conditional():
    C = m.conditional_rows_given_columns(m.joint(m.AD_SURVEY))
    np.testing.assert_allclose(C.sum(axis=0), 1)
    assert C[0, 0] == pytest.approx(0.3)                  # P(bought | saw ad)
    assert C[0, 1] == pytest.approx(60 / 700)             # P(bought | no ad)


def test_independence():
    assert not m.are_independent(m.joint(m.AD_SURVEY))
    assert m.are_independent(np.outer([0.2, 0.8], [0.5, 0.3, 0.2]))


def test_monty_hall():
    stay, switch = m.monty_hall(False, seed=7), m.monty_hall(True, seed=7)
    assert stay == pytest.approx(1 / 3, abs=0.01)
    assert switch == pytest.approx(2 / 3, abs=0.01)
    assert stay + switch == pytest.approx(1)
