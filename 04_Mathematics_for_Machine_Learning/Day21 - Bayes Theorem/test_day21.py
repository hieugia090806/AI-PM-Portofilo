"""Tests for Day 21. Run: python -m pytest -v"""
import numpy as np
import pytest

import bayes as m
from checker import Expected

E = Expected(__file__)


def test_posterior_positive():
    p = m.posterior_positive(0.01, 0.95, 0.95)
    assert p == pytest.approx(0.0095 / (0.0095 + 0.0495))
    assert p < 0.2                                        # still unlikely to be sick
    assert m.posterior_positive(0.5, 0.9, 0.9) == pytest.approx(0.9)


def test_sequential():
    out = m.sequential_posterior(0.01, 0.95, 0.95, [True, True, False])
    assert len(out) == 3
    assert out[0] == pytest.approx(m.posterior_positive(0.01, 0.95, 0.95))
    assert out[1] > out[0] and out[2] < out[1]
    E.check("sequence", out)


def test_bayes_update():
    # which of three dice was rolled, given we saw a 6? (fair, loaded towards 6, never 6)
    post = m.bayes_update([1 / 3, 1 / 3, 1 / 3], [1 / 6, 1 / 2, 0])
    np.testing.assert_allclose(post, [0.25, 0.75, 0])
    np.testing.assert_allclose(m.bayes_update([0.9, 0.1], [0.1, 0.9]), [0.5, 0.5])


def test_beta():
    assert m.beta_update(1, 1, 48, 952) == (49, 953)
    assert m.beta_mean(2, 8) == pytest.approx(0.2)


def test_ab():
    a = m.beta_update(1, 1, 48, 952)
    b = m.beta_update(1, 1, 63, 937)
    p = m.prob_b_beats_a(a, b, seed=21)
    assert 0.85 < p < 0.99
    assert m.prob_b_beats_a((50, 50), (50, 50), seed=1) == pytest.approx(0.5, abs=0.01)
    E.check("p_b_better", p)
