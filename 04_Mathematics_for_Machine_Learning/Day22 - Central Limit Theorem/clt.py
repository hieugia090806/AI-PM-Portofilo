"""Day 22: Law of Large Numbers, Central Limit Theorem, standard errors and confidence intervals.

Fill in every TODO, then run: python -m pytest -v
"""
import numpy as np


def delivery_times(rng, size):
    """Skewed delivery times in minutes: 10 + exponential with mean 20 (true mean 30, sd 20)."""
    return 10 + rng.exponential(20, size)


def running_mean(x):
    """Mean of the first 1, 2, ..., n values."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def sample_means(sampler, sample_size, n_samples, seed=0):
    """Array of n_samples means, each of sample_size draws: sampler(rng, (n_samples, sample_size)).mean(axis=1)."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def standard_error(x):
    """Sample standard deviation (ddof=1) divided by sqrt(n)."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def confidence_interval(x, z=1.96):
    """(mean - z SE, mean + z SE) as two floats."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def coverage(sampler, true_mean, sample_size, trials=10_000, seed=0, z=1.96):
    """Fraction of `trials` experiments (each sampler(rng, (trials, sample_size)) row) whose
    confidence interval contains true_mean."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def skewness(x):
    """mean(((x - mean) / sd)³) with sd computed with ddof=0."""
    # TODO
    raise NotImplementedError("TODO: implement this")


if __name__ == "__main__":
    rng = np.random.default_rng(21)
    one_day = delivery_times(rng, 200)
    print("running mean after 10, 50, 200 orders:", running_mean(one_day)[[9, 49, 199]].round(2))
    print("95% CI for the mean delivery time:", tuple(round(v, 2) for v in confidence_interval(one_day)))
    for n in (1, 5, 30, 100):
        means = sample_means(delivery_times, n, 20_000, seed=n)
        print(f"n={n:3}: sd of means {means.std():.2f} (theory {20 / np.sqrt(n):.2f}), skewness {skewness(means):.2f}")
    print("coverage with n=5:", coverage(delivery_times, 30, 5), " n=50:", coverage(delivery_times, 30, 50))
