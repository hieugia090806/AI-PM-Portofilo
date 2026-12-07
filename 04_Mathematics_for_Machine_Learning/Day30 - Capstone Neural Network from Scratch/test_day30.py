"""Tests for Day 30. Run: python -m pytest -v"""
import numpy as np
import pytest

import neural_net as m
from checker import Expected

E = Expected(__file__)

X, Y = m.make_spirals(seed=30)
X_TEST, Y_TEST = m.make_spirals(seed=31)


def test_init():
    net = m.TwoLayerNet(2, 50, 3, seed=0)
    p = net.params
    assert p["W1"].shape == (2, 50) and p["b1"].shape == (50,)
    assert p["W2"].shape == (50, 3) and p["b2"].shape == (3,)
    assert (p["b1"] == 0).all() and (p["b2"] == 0).all()
    big = m.TwoLayerNet(400, 1000, 3, seed=0).params["W1"]
    assert big.std() == pytest.approx(np.sqrt(2 / 400), rel=0.02)
    E.check("W1_seed0", p["W1"][:, :3])


def test_forward_shapes():
    net = m.TwoLayerNet(2, 20, 3, seed=0)
    S, cache = net.forward(X)
    assert S.shape == (300, 3)
    assert net.predict(X).shape == (300,)


def test_initial_loss_is_log3():
    net = m.TwoLayerNet(2, 100, 3, seed=0)
    for k in ("W1", "W2"):
        net.params[k] *= 1e-3                   # tiny weights: all classes equally likely
    loss, _ = net.loss_and_grads(X, Y, reg=0.0)
    assert loss == pytest.approx(np.log(3), abs=1e-3)


def test_gradient_check():
    net = m.TwoLayerNet(2, 10, 3, seed=1)
    _, grads = net.loss_and_grads(X[::10], Y[::10], reg=1e-3)
    assert set(grads) == {"W1", "b1", "W2", "b2"}
    assert m.gradient_check(net, X[::10], Y[::10], reg=1e-3) < 1e-5


def test_training_beats_linear_baseline():
    net = m.TwoLayerNet(2, 100, 3, seed=0)
    hist = m.train(net, X, Y, lr=1.0, epochs=3000, reg=1e-3)
    assert len(hist) == 3000 and hist[-1] < hist[0] / 3
    train_acc, test_acc = m.accuracy(net.predict(X), Y), m.accuracy(net.predict(X_TEST), Y_TEST)
    baseline = m.softmax_regression(X, Y)
    assert train_acc > 0.95 and test_acc > 0.9
    assert baseline < 0.65
    E.check("accuracies", [train_acc, test_acc, baseline])
    E.check("loss_first_last", [hist[0], hist[-1]])


def test_report(tmp_path):
    results = dict(hidden=100, epochs=3000, lr=1.0, reg=1e-3, first_loss=1.1, final_loss=0.2,
                   train_acc=0.99, test_acc=0.95, baseline_acc=0.51, grad_check=3e-9)
    path = tmp_path / "training_report.md"
    text = m.write_report(path, results)
    assert path.read_text(encoding="utf-8") == text
    for line in ["# Spiral Classifier Training Report", "## Setup", "- Hidden units: 100",
                 "| Test accuracy | 95.0% |", "| Linear baseline accuracy | 51.0% |", "## Conclusion"]:
        assert line in text
