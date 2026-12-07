"""Tests for Day 13. Run: python -m pytest -v"""
import numpy as np
import pytest

import chain_rule as m
from checker import Expected

E = Expected(__file__)


def num_diff(f, x, h=1e-6):
    return (f(x + h) - f(x - h)) / (2 * h)


def test_sigmoid():
    assert m.sigmoid(0) == pytest.approx(0.5)
    np.testing.assert_allclose(m.sigmoid(np.array([-100.0, 100.0])), [0, 1], atol=1e-12)
    for z in (-2.0, 0.0, 1.5):
        assert m.sigmoid_derivative(z) == pytest.approx(num_diff(m.sigmoid, z), rel=1e-6)


def test_chain_derivative():
    d = m.chain_derivative(np.cos, lambda x: x ** 2, lambda x: 2 * x, 1.3)      # d/dx sin(x²)
    assert d == pytest.approx(num_diff(lambda x: np.sin(x ** 2), 1.3), rel=1e-6)


def test_graph():
    f, g = m.graph_forward_backward(2.0, -3.0, 4.0)
    assert f == pytest.approx(4)
    assert g == pytest.approx({"x": 12, "y": -8, "z": -4})
    fx = lambda v: (v * -3.0 + 4.0) ** 2
    assert g["x"] == pytest.approx(num_diff(fx, 2.0), rel=1e-6)


def test_neuron_forward():
    z, a = m.neuron_forward([1.0, 2.0], [0.5, -0.25], 0.1)
    assert z == pytest.approx(0.1)
    assert a == pytest.approx(m.sigmoid(0.1))


def test_neuron_backward_matches_numeric():
    x, w, b, y = np.array([0.7, -1.2]), np.array([0.3, 0.8]), -0.2, 1.0
    loss, dw, db = m.neuron_backward(x, w, b, y)
    L = lambda w_, b_: (m.sigmoid(w_ @ x + b_) - y) ** 2
    assert loss == pytest.approx(L(w, b))
    assert dw[0] == pytest.approx(num_diff(lambda t: L(np.array([t, w[1]]), b), w[0]), rel=1e-6)
    assert dw[1] == pytest.approx(num_diff(lambda t: L(np.array([w[0], t]), b), w[1]), rel=1e-6)
    assert db == pytest.approx(num_diff(lambda t: L(w, t), b), rel=1e-6)


def test_train_or_gate():
    w, b = m.train_neuron(m.OR_X, m.OR_Y)
    preds = [m.neuron_forward(x, w, b)[1] for x in m.OR_X]
    assert [p > 0.5 for p in preds] == [False, True, True, True]
    E.check("or_weights", [w, b])
