"""Day 24: Hypothesis tests for A/B experiments: z test, permutation test, bootstrap and sample size.

Fill in every TODO, then run: python -m pytest -v
"""
import math

import numpy as np


def normal_cdf(z):
    """Standard normal CDF Φ(z) using math.erf (float)."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def two_proportion_ztest(x_a, n_a, x_b, n_b):
    """(z, two sided p value) for the difference between conversion rates x_b/n_b and x_a/n_a."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def permutation_test(a, b, n_perm=10_000, seed=0):
    """Two sided permutation p value for the difference in means of a and b (float)."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def bootstrap_ci(x, stat=np.mean, n_boot=5000, alpha=0.05, seed=0):
    """Percentile bootstrap confidence interval (low, high) for stat(x)."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def sample_size(p1, p2, z_alpha=1.959964, z_beta=0.841621):
    """Users needed per group to detect p1 vs p2 (5% significance and 80% power by default), rounded up."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def decide(p_value, alpha=0.05):
    """"significant" if p_value < alpha else "not significant"."""
    # TODO
    raise NotImplementedError("TODO: implement this")


if __name__ == "__main__":
    z, p = two_proportion_ztest(500, 10_000, 560, 10_000)
    print(f"old model 5.0% vs new 5.6%: z={z:.2f}, p={p:.4f} -> {decide(p)}")
    print("users needed per group to detect 5.0% -> 5.6%:", sample_size(0.05, 0.056))
    rng = np.random.default_rng(24)
    old_time = rng.exponential(30, 80)          # seconds spent on page
    new_time = rng.exponential(38, 80)
    print("permutation p value for time on page:", permutation_test(old_time, new_time, 5000))
    print("bootstrap 95% CI of new mean:", tuple(round(v, 1) for v in bootstrap_ci(new_time)))
