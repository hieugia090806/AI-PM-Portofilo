"""Day 21: Bayes' theorem for medical tests, discrete updates and a Bayesian A/B test.

Fill in every TODO, then run: python -m pytest -v
"""
import numpy as np


def posterior_positive(prior, sensitivity, specificity):
    """P(sick | positive test)."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def sequential_posterior(prior, sensitivity, specificity, results):
    """Update P(sick) after each test result in order (True = positive, False = negative).
    Return the list of posteriors after each result."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def bayes_update(prior, likelihood):
    """Posterior over discrete hypotheses: prior * likelihood normalised to sum to 1."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def beta_update(alpha, beta, successes, failures):
    """Posterior Beta parameters (alpha', beta') after observing the data."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def beta_mean(alpha, beta):
    """Mean of Beta(alpha, beta)."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def prob_b_beats_a(a, b, n=200_000, seed=0):
    """Monte Carlo estimate of P(rate_B > rate_A) where rate_A ~ Beta(*a), rate_B ~ Beta(*b).
    Use rng = np.random.default_rng(seed); draw the A samples first, then the B samples."""
    # TODO
    raise NotImplementedError("TODO: implement this")


if __name__ == "__main__":
    print("P(dengue | positive) with 1% prevalence:", round(posterior_positive(0.01, 0.95, 0.95), 3))
    print("after +, +, -:", [round(p, 3) for p in sequential_posterior(0.01, 0.95, 0.95, [True, True, False])])
    # checkout button A/B test with a Beta(1, 1) prior
    a = beta_update(1, 1, successes=48, failures=952)
    b = beta_update(1, 1, successes=63, failures=937)
    print("mean rate A", round(beta_mean(*a), 4), "B", round(beta_mean(*b), 4))
    print("P(B better than A) =", round(prob_b_beats_a(a, b), 3))
