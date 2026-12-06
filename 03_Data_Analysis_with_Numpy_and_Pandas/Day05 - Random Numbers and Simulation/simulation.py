"""Day 05: Random numbers and simulation.

Always use the generator you are given (rng), and call it EXACTLY as the docstring says:
with the same seed, the same calls give the same "random" numbers, so the tests can check your results.
Fill in every TODO, then run: python -m pytest -v
"""
import numpy as np


def make_rng(seed):
    """Return a NumPy random Generator created with np.random.default_rng(seed)."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def roll_dice(rng, n_rolls, n_dice=2):
    """Roll n_dice six-sided dice n_rolls times and return the sum of each roll: shape (n_rolls,).

    Use ONE call: rng.integers(1, 7, size=(n_rolls, n_dice)).
    """
    # TODO
    raise NotImplementedError("TODO: implement this")


def sum_probabilities(sums):
    """Probability of each total 2..12 (11 values) from an array of two-dice sums, rounded to 3 decimals.

    Use np.bincount(sums, minlength=13) and drop the impossible totals 0 and 1.
    """
    # TODO
    raise NotImplementedError("TODO: implement this")


def estimate_pi(rng, n):
    """Monte Carlo: x = rng.random(n), then y = rng.random(n). Pi is about 4 * (share of points with
    x**2 + y**2 <= 1). Return it rounded to 3 decimals as a Python float."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def simulate_ab_test(rng, n_visitors, rate_a, rate_b):
    """Simulate an A/B test. First a = rng.random(n_visitors) < rate_a, then b = rng.random(n_visitors) < rate_b.

    Return {'conversions_a': int, 'conversions_b': int, 'rate_a': float, 'rate_b': float, 'lift_pct': float}
    with the observed rates rounded to 4 decimals and lift_pct = (rate_b - rate_a) / rate_a * 100 rounded to 1.
    """
    # TODO
    raise NotImplementedError("TODO: implement this")


def bootstrap_mean_ci(rng, data, n_boot=2000, level=95):
    """Bootstrap confidence interval for the mean.

    samples = rng.choice(data, size=(n_boot, len(data)), replace=True); means = samples.mean(axis=1);
    return (low, high) = the (100-level)/2 and 100-(100-level)/2 percentiles of the means, rounded to 2.
    """
    # TODO
    raise NotImplementedError("TODO: implement this")


def train_test_indices(rng, n, test_fraction=0.2):
    """Shuffle 0..n-1 with rng.permutation(n); the first round(n * test_fraction) indices are the test set.

    Return (train_idx, test_idx), each sorted ascending.
    """
    # TODO
    raise NotImplementedError("TODO: implement this")


if __name__ == "__main__":
    rng = make_rng(42)
    print(sum_probabilities(roll_dice(rng, 100_000)))
    print(estimate_pi(make_rng(0), 1_000_000))
    print(simulate_ab_test(make_rng(1), 20_000, 0.050, 0.056))
