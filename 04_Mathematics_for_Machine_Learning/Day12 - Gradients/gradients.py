"""Day 12: Gradients, gradient checking and Jacobians.

Fill in every TODO, then run: python -m pytest -v
"""
import numpy as np


def mountain(p):
    """Height (km) of a hill: a main peak at (2, 1) and a smaller one at (-1, -1)."""
    x, y = p
    return 1.0 * np.exp(-((x - 2) ** 2 + (y - 1) ** 2) / 2) + 0.6 * np.exp(-((x + 1) ** 2 + (y + 1) ** 2))


def numerical_gradient(f, x, h=1e-5):
    """Gradient of the scalar function f at x (1D array) by central differences, one coordinate at a time."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def gradient_check(g_analytic, g_numeric):
    """Relative error ‖a - n‖ / max(‖a‖ + ‖n‖, 1e-12) as a float."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def quadratic_gradient(A, b, x):
    """Gradient of f(x) = ½ xᵀ A x - bᵀ x for symmetric A."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def mse_gradient(w, X, y):
    """Gradient of the mean squared error ‖X w - y‖² / n with respect to w."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def directional_derivative(f, x, direction):
    """Rate of change of f at x along `direction` (normalised to a unit vector first). Float."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def steepest_ascent(f, x):
    """Unit vector pointing in the direction of steepest increase of f at x."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def numerical_jacobian(F, x, h=1e-5):
    """(m, n) Jacobian of the vector function F: ℝⁿ -> ℝᵐ at x, by central differences."""
    # TODO
    raise NotImplementedError("TODO: implement this")


if __name__ == "__main__":
    here = np.array([0.5, 0.0])
    print("height:", round(mountain(here), 3), "km")
    print("gradient:", numerical_gradient(mountain, here).round(4))
    print("steepest way up:", steepest_ascent(mountain, here).round(3))
    print("slope going east:", round(directional_derivative(mountain, here, [1, 0]), 4))
