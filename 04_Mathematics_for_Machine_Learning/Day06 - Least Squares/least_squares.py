"""Day 06: Least squares, polynomial fitting and projections.

Fill in every TODO, then run: python -m pytest -v
"""
import numpy as np


def apartment_data(n=120, seed=6):
    """Synthetic Thu Duc apartments: size (m²), distance to centre (km) -> price (billion VND)."""
    rng = np.random.default_rng(seed)
    size = rng.uniform(35, 120, n)
    dist = rng.uniform(2, 20, n)
    price = 0.6 + 0.045 * size - 0.08 * dist + rng.normal(0, 0.25, n)
    return np.column_stack([size, dist]), price


def temperature_data(seed=6):
    """Hourly temperature (°C) over one day in Ho Chi Minh City, with sensor noise."""
    rng = np.random.default_rng(seed)
    hours = np.arange(24, dtype=float)
    temp = 27 + 5 * np.sin((hours - 9) * np.pi / 12) + rng.normal(0, 0.4, 24)
    return hours, temp


def design_matrix(X):
    """Prepend a column of ones (intercept) to X of shape (n, d)."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def normal_equation(X, y):
    """Least squares weights (intercept first) by solving (Aᵀ A) w = Aᵀ y with A = design_matrix(X)."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def polynomial_features(x, degree):
    """(n, degree + 1) matrix with columns x**0, x**1, ..., x**degree."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def fit_polynomial(x, y, degree):
    """Coefficients c0..c_degree (lowest power first) fitted with np.linalg.lstsq."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def predict_polynomial(coefs, x):
    """Evaluate c0 + c1 x + c2 x² + ... at every x."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def rmse(y, y_hat):
    """Root mean squared error as a float."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def projection_matrix(A):
    """P = A (AᵀA)⁻¹ Aᵀ computed with np.linalg.solve (no inverse)."""
    # TODO
    raise NotImplementedError("TODO: implement this")


if __name__ == "__main__":
    X, price = apartment_data()
    w = normal_equation(X, price)
    print(f"price ≈ {w[0]:.2f} + {w[1]:.3f}·size {w[2]:+.3f}·distance  (billion VND)")
    hours, temp = temperature_data()
    for d in (1, 3, 5):
        c = fit_polynomial(hours, temp, d)
        print(f"degree {d}: RMSE {rmse(temp, predict_polynomial(c, hours)):.3f} °C")
