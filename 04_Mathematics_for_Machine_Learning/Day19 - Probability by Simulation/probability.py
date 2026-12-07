"""Day 19: Probability by simulation, joint and conditional tables, independence and Monty Hall.

Fill in every TODO, then run: python -m pytest -v
"""
import numpy as np

# survey of 1000 shoppers: rows = bought (yes, no), columns = saw the ad (yes, no)
AD_SURVEY = np.array([[90, 60],
                      [210, 640]])


def estimate_probability(sampler, event, n=100_000, seed=0):
    """Draw samples = sampler(rng, n) with rng = np.random.default_rng(seed) and return the
    fraction for which event(samples) is True (float)."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def birthday_exact(k):
    """Probability that at least two of k people share a birthday (365 equally likely days)."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def birthday_simulated(k, trials=100_000, seed=0):
    """Simulated estimate of birthday_exact(k) using rng.integers(0, 365, size=(trials, k))."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def joint(counts):
    """Joint probability table: counts divided by the total."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def marginals(P):
    """(row marginal, column marginal) of a joint table."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def conditional_rows_given_columns(P):
    """Table of P(row | column): each column divided by its column total."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def are_independent(P, tol=1e-9):
    """True if P equals the outer product of its marginals (within tol)."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def monty_hall(switch, trials=100_000, seed=0):
    """Fraction of games won. The car is behind a random door, you pick a random door,
    the host opens another goat door; you then switch or stay."""
    # TODO
    raise NotImplementedError("TODO: implement this")


if __name__ == "__main__":
    two_dice = lambda rng, n: rng.integers(1, 7, (n, 2)).sum(axis=1)
    print("P(sum of two dice = 7) ≈", estimate_probability(two_dice, lambda s: s == 7), "(exact 1/6)")
    for k in (10, 23, 50):
        print(f"birthday k={k}: exact {birthday_exact(k):.3f} simulated {birthday_simulated(k):.3f}")
    P = joint(AD_SURVEY)
    print("P(bought | saw ad) =", conditional_rows_given_columns(P)[0, 0].round(3),
          " P(bought | no ad) =", conditional_rows_given_columns(P)[0, 1].round(3))
    print("Monty Hall: stay", monty_hall(False), "switch", monty_hall(True))
