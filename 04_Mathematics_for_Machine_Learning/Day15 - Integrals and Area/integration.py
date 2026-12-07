"""Day 15: Numerical integration and the area under a ROC curve.

Fill in every TODO, then run: python -m pytest -v
"""
import numpy as np

# ROC points (false positive rate, true positive rate) of a churn model at different thresholds
ROC_FPR = np.array([0.0, 0.05, 0.1, 0.2, 0.35, 0.5, 0.75, 1.0])
ROC_TPR = np.array([0.0, 0.30, 0.50, 0.68, 0.82, 0.90, 0.97, 1.0])


def normal_pdf(x, mu=0.0, sigma=1.0):
    return np.exp(-0.5 * ((x - mu) / sigma) ** 2) / (sigma * np.sqrt(2 * np.pi))


def riemann(f, a, b, n=100, rule="mid"):
    """Riemann sum with n rectangles; rule is "left", "right" or "mid" (else ValueError). Float."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def trapezoid(f, a, b, n=100):
    """Trapezoid rule with n slices. Float."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def simpson(f, a, b, n=100):
    """Simpson's rule with n slices (n must be even, else ValueError). Float."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def monte_carlo(f, a, b, n=10_000, seed=0):
    """(b - a) * mean of f at n uniform random points from np.random.default_rng(seed). Float."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def auc(fpr, tpr):
    """Area under the ROC curve with the trapezoid rule over the given points (sorted by fpr). Float.
    Do not use np.trapz / np.trapezoid."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def probability_between(pdf, a, b):
    """∫_a^b pdf(x) dx using simpson with n = 1000."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def expected_value(pdf, a, b):
    """∫_a^b x pdf(x) dx using simpson with n = 1000."""
    # TODO
    raise NotImplementedError("TODO: implement this")


if __name__ == "__main__":
    print("∫ sin from 0 to π = 2")
    for name, val in [("left", riemann(np.sin, 0, np.pi, 20, "left")), ("mid", riemann(np.sin, 0, np.pi, 20)),
                      ("trapezoid", trapezoid(np.sin, 0, np.pi, 20)), ("simpson", simpson(np.sin, 0, np.pi, 20)),
                      ("monte carlo", monte_carlo(np.sin, 0, np.pi, 20))]:
        print(f"  {name:12} {val:.8f}  error {abs(val - 2):.1e}")
    print("P(-1.96 < Z < 1.96) =", round(probability_between(normal_pdf, -1.96, 1.96), 4))
    print("churn model AUC =", round(auc(ROC_FPR, ROC_TPR), 4))
