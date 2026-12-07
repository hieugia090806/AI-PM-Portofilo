"""Day 17: Hessians, classifying critical points, convexity and Newton's method in many dimensions.

Fill in every TODO, then run: python -m pytest -v
"""
import numpy as np


def numerical_hessian(f, x, h=1e-4):
    """(n, n) matrix of second derivatives of f at x by central differences (see the README formula)."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def eigen_signs(H, tol=1e-6):
    """"positive definite" (all eigenvalues > tol), "negative definite" (all < -tol),
    "indefinite" (some > tol and some < -tol) or otherwise "semidefinite"."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def classify_critical_point(f, x):
    """"minimum", "maximum", "saddle" or "inconclusive" from the Hessian at x."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def looks_convex(f, points):
    """True if the numerical Hessian has all eigenvalues >= -1e-6 at every point."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def newton_method(grad, hess, x0, tol=1e-10, max_iter=100):
    """Repeat x <- x - d where hess(x) d = grad(x), until ‖d‖ < tol. Return (x, steps)."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def logistic_loss_hessian(w, X):
    """Hessian of the mean logistic loss: Xᵀ diag(p (1 - p)) X / n with p = sigmoid(X w)."""
    # TODO
    raise NotImplementedError("TODO: implement this")


if __name__ == "__main__":
    tests = {"bowl x²+y²": (lambda p: p[0] ** 2 + p[1] ** 2, [0, 0]),
             "dome -x²-2y²": (lambda p: -p[0] ** 2 - 2 * p[1] ** 2, [0, 0]),
             "saddle x²-y²": (lambda p: p[0] ** 2 - p[1] ** 2, [0, 0]),
             "flat x⁴+y⁴": (lambda p: p[0] ** 4 + p[1] ** 4, [0, 0])}
    for name, (f, x) in tests.items():
        print(f"{name:14} -> {classify_critical_point(f, np.array(x, dtype=float))}")
