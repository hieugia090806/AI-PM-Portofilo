"""Day 05: Solving linear systems with Gaussian elimination, rank and conditioning.

Fill in every TODO, then run: python -m pytest -v
"""
import numpy as np


def gaussian_elimination(A, b, tol=1e-12):
    """Solve the square system A x = b with partial pivoting and back substitution.
    Raise ValueError if a pivot's absolute value is below tol (singular system).
    Do NOT use np.linalg in this function."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def classify_system(A, b):
    """Return "unique", "infinite" or "none" using the ranks of A and of the augmented matrix [A | b]."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def residual_norm(A, x, b):
    """‖A x - b‖₂ as a float."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def blend_amounts(prices, caffeine, total_kg, total_cost, total_caffeine):
    """kg of each of three beans so that the blend weighs total_kg, costs total_cost
    and contains total_caffeine grams of caffeine.

    prices[i] is the cost per kg of bean i, caffeine[i] the grams of caffeine per kg."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def hilbert(n):
    """The n x n Hilbert matrix H[i, j] = 1 / (i + j + 1)."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def digits_lost(A):
    """log10 of the condition number of A (roughly how many decimal digits a solve can lose)."""
    # TODO
    raise NotImplementedError("TODO: implement this")


if __name__ == "__main__":
    kg = blend_amounts(prices=[180_000, 250_000, 400_000], caffeine=[22, 12, 14],
                       total_kg=10, total_cost=2_500_000, total_caffeine=160)
    print("kg of robusta, arabica, culi:", kg.round(3))
    for n in (3, 6, 9, 12):
        print(f"hilbert({n}) loses about {digits_lost(hilbert(n)):.1f} digits")
