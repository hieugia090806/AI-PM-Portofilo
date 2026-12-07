"""Tests for Day 18. Run: python -m pytest -v"""
import math

import pytest

import autograd as m
from autograd import Value
from checker import Expected

E = Expected(__file__)


def num_grad(f, x, h=1e-6):
    return (f(x + h) - f(x - h)) / (2 * h)


def test_add_mul():
    a, b = Value(2.0), Value(-3.0)
    c = a * b + a
    c.backward()
    assert c.data == pytest.approx(-4)
    assert a.grad == pytest.approx(-2)          # b + 1
    assert b.grad == pytest.approx(2)


def test_reuse_accumulates():
    x = Value(3.0)
    y = x * x + x
    y.backward()
    assert x.grad == pytest.approx(7)           # 2x + 1


def test_pow_and_division():
    x = Value(2.0)
    y = x ** 3 / 4 - 1 / x
    y.backward()
    assert y.data == pytest.approx(1.5)
    assert x.grad == pytest.approx(3 * 4 / 4 + 1 / 4)


def test_exp_tanh_relu():
    for fn, ref in [(lambda v: v.exp(), math.exp), (lambda v: v.tanh(), math.tanh)]:
        x = Value(0.7)
        y = fn(x)
        y.backward()
        assert y.data == pytest.approx(ref(0.7))
        assert x.grad == pytest.approx(num_grad(ref, 0.7), rel=1e-6)
    p, n = Value(1.5), Value(-1.5)
    (p.relu() + n.relu()).backward()
    assert (p.grad, n.grad) == (1.0, 0.0)


def test_deep_expression_matches_numeric():
    def f(x):
        v = Value(x)
        out = ((v * 2 + 1).tanh() * v.exp() - v ** 2).relu() + v / 3
        return v, out

    v, out = f(0.4)
    out.backward()
    ref = lambda x: max(0.0, math.tanh(2 * x + 1) * math.exp(x) - x ** 2) + x / 3
    assert out.data == pytest.approx(ref(0.4))
    assert v.grad == pytest.approx(num_grad(ref, 0.4), rel=1e-6)


def test_neuron():
    xs = [Value(1.0), Value(-2.0)]
    ws = [Value(0.5), Value(0.25)]
    b = Value(0.3)
    out = m.neuron(xs, ws, b)
    out.backward()
    assert out.data == pytest.approx(math.tanh(0.3))
    assert ws[0].grad == pytest.approx((1 - math.tanh(0.3) ** 2) * 1.0)
    assert xs[1].grad == pytest.approx((1 - math.tanh(0.3) ** 2) * 0.25)


def test_fit_line():
    xs = [0, 1, 2, 3, 4, 5]
    ys = [2 * x + 1 for x in xs]
    w, b = m.fit_line(xs, ys, lr=0.02, epochs=2000)
    assert isinstance(w, float)
    assert w == pytest.approx(2, abs=1e-3)
    assert b == pytest.approx(1, abs=1e-3)
    E.check("noisy_fit", list(m.fit_line(xs, [1.1, 2.9, 5.2, 7.1, 8.8, 11.2], lr=0.02, epochs=2000)))
