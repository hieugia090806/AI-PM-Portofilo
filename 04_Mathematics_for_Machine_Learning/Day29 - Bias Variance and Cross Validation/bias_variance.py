"""Day 29: Measuring bias and variance, and choosing model complexity with k fold cross validation.

Fill in every TODO, then run: python -m pytest -v
"""
import numpy as np

X_GRID = np.linspace(0, 1, 50)


def true_f(x):
    return np.sin(2 * np.pi * x)


def make_data(n, rng, noise=0.3):
    """n points with x ~ Uniform(0, 1) and y = sin(2πx) + Normal(0, noise)."""
    x = rng.uniform(0, 1, n)
    return x, true_f(x) + rng.normal(0, noise, n)


def fit_poly(x, y, degree, lam=0.0):
    """Polynomial coefficients (lowest power first) minimising ‖A c - y‖² + lam ‖c[1:]‖²,
    with A = np.vander(x, degree + 1, increasing=True). Solve with np.linalg.lstsq when lam == 0,
    otherwise with the ridge normal equation."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def predict_poly(c, x):
    """Evaluate the polynomial with coefficients c at x."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def kfold_indices(n, k=5, seed=0):
    """List of k (train_idx, val_idx) pairs from np.array_split(rng.permutation(n), k)."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def cv_mse(x, y, degree, k=5, lam=0.0, seed=0):
    """Average validation MSE over the k folds (float)."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def choose(x, y, candidates, k=5, seed=0):
    """The (degree, lam) pair from candidates with the lowest cv_mse (first one wins ties)."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def bias_variance(degree, lam=0.0, n_datasets=200, n_points=30, seed=0):
    """(bias², variance) of the polynomial model on X_GRID, from n_datasets fresh datasets
    drawn with make_data(n_points, rng) and rng = np.random.default_rng(seed). Floats."""
    # TODO
    raise NotImplementedError("TODO: implement this")


if __name__ == "__main__":
    for d in (1, 3, 5, 9):
        b2, var = bias_variance(d)
        print(f"degree {d}: bias² {b2:.3f}  variance {var:.3f}  sum {b2 + var:.3f}")
    rng = np.random.default_rng(29)
    x, y = make_data(60, rng)
    cands = [(d, lam) for d in (1, 3, 5, 9, 12) for lam in (0.0, 1e-3, 1e-1)]
    print("cross validation picks (degree, λ):", choose(x, y, cands))
