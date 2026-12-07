"""Tests for Day 28. Run: python -m pytest -v"""
import numpy as np
import pytest

import logreg as m
from checker import Expected

E = Expected(__file__)


def test_sigmoid_stable():
    with np.errstate(over="raise", invalid="raise", divide="raise"):
        out = m.sigmoid(np.array([-1000.0, 0.0, 1000.0]))
    np.testing.assert_allclose(out, [0, 0.5, 1])


def test_loss_and_gradient():
    Xb, y = m.student_data(60)
    w = np.array([-2.0, 0.05, 0.02])
    assert m.log_loss(np.zeros(3), Xb, y) == pytest.approx(np.log(2))
    g = m.log_loss_gradient(w, Xb, y)
    h = 1e-6
    num = [(m.log_loss(w + e, Xb, y) - m.log_loss(w - e, Xb, y)) / (2 * h) for e in np.eye(3) * h]
    np.testing.assert_allclose(g, num, rtol=1e-5, atol=1e-9)


def test_gd_and_momentum_steps():
    w, g = np.array([1.0, 2.0]), np.array([0.5, -1.0])
    np.testing.assert_allclose(m.GD(0.1).step(w, g), [0.95, 2.1])
    mo = m.Momentum(0.1, 0.9)
    w1 = mo.step(w, g)
    w2 = mo.step(w1, g)
    np.testing.assert_allclose(w2, w1 - 0.1 * 1.9 * g)


def test_adam_first_step_is_lr_sized():
    ad = m.Adam(lr=0.01)
    w = ad.step(np.zeros(3), np.array([1e-4, -50.0, 3.0]))
    np.testing.assert_allclose(np.abs(w), 0.01, rtol=1e-3)          # same size whatever the gradient scale
    assert ad.t == 1


def test_training():
    Xb, y = m.student_data()
    results = {}
    for name, opt in [("gd", m.GD(0.0005)), ("momentum", m.Momentum(0.0005)), ("adam", m.Adam(0.05))]:
        w, losses = m.train(Xb, y, opt, epochs=3000)
        assert len(losses) == 3000 and losses[-1] < losses[0]
        results[name] = (w, losses[-1])
    assert results["adam"][1] < results["momentum"][1] < results["gd"][1]
    w = results["adam"][0]
    assert w[1] > 0 and w[2] > 0                                       # more study and attendance help
    assert m.accuracy(w, Xb, y) > 0.75
    E.check("final_losses", [results[k][1] for k in ("gd", "momentum", "adam")])
    E.check("adam_w", w)


def test_accuracy():
    Xb = np.array([[1.0, 2.0], [1.0, -2.0]])
    assert m.accuracy(np.array([0.0, 1.0]), Xb, np.array([1.0, 0.0])) == 1.0
    assert m.accuracy(np.array([0.0, -1.0]), Xb, np.array([1.0, 0.0])) == 0.0
