"""Tests for Day 05. Run: python -m pytest -v"""
import numpy as np

import simulation as m
from checker import Expected

E = Expected(__file__)


def test_make_rng():
    assert isinstance(m.make_rng(1), np.random.Generator)
    assert m.make_rng(7).random() == np.random.default_rng(7).random()


def test_roll_dice():
    sums = m.roll_dice(m.make_rng(42), 1000)
    assert sums.shape == (1000,) and sums.min() >= 2 and sums.max() <= 12
    E.check("roll_dice_first_20", sums[:20])
    assert m.roll_dice(m.make_rng(1), 5, n_dice=3).max() <= 18


def test_sum_probabilities():
    probs = m.sum_probabilities(m.roll_dice(m.make_rng(42), 100_000))
    assert probs.shape == (11,) and abs(probs.sum() - 1) < 0.01
    assert probs.argmax() == 5, "7 should be the most likely total"
    E.check("sum_probabilities", probs)


def test_estimate_pi():
    est = m.estimate_pi(m.make_rng(0), 200_000)
    assert isinstance(est, float) and abs(est - np.pi) < 0.02
    E.check("estimate_pi", est)


def test_ab_test():
    res = m.simulate_ab_test(m.make_rng(1), 20_000, 0.050, 0.056)
    assert set(res) == {"conversions_a", "conversions_b", "rate_a", "rate_b", "lift_pct"}
    E.check("simulate_ab_test", res)


def test_bootstrap():
    delivery_days = np.array([2, 3, 3, 4, 2, 5, 3, 2, 6, 3, 4, 2, 3, 7, 3, 2, 4, 3, 3, 5])
    low, high = m.bootstrap_mean_ci(m.make_rng(5), delivery_days)
    assert low < delivery_days.mean() < high
    E.check("bootstrap_mean_ci", [low, high])


def test_train_test_indices():
    train, test = m.train_test_indices(m.make_rng(3), 50, 0.2)
    assert len(test) == 10 and len(train) == 40
    assert sorted(np.concatenate([train, test]).tolist()) == list(range(50))
    E.check("train_test_indices", {"train": train, "test": test})
