"""Day 27: Linear regression trained with batch gradient descent, mini batch SGD and ridge.

Fill in every TODO, then run: python -m pytest -v
"""
import numpy as np

FEATURES = ["distance_km", "duration_min", "is_raining", "hour"]


def ride_data(n=500, seed=27):
    """Synthetic ride hailing fares (thousand VND)."""
    rng = np.random.default_rng(seed)
    dist = rng.uniform(1, 25, n)
    dur = dist * rng.uniform(2.5, 5, n) + rng.normal(0, 3, n)
    rain = rng.integers(0, 2, n)
    hour = rng.integers(0, 24, n)
    fare = 12 + 8.5 * dist + 0.6 * dur + 15 * rain + rng.normal(0, 6, n)
    return np.column_stack([dist, dur, rain, hour]).astype(float), fare


def add_bias(X):
    return np.column_stack([np.ones(len(X)), X])


def train_test_split(X, y, test_ratio=0.2, seed=0):
    """Shuffle with np.random.default_rng(seed).permutation and return X_train, X_test, y_train, y_test;
    the first round(test_ratio * n) shuffled rows form the test set."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def fit_standardizer(X):
    """(mean, std) of each column (std with ddof=0)."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def apply_standardizer(X, mean, std):
    """(X - mean) / std"""
    # TODO
    raise NotImplementedError("TODO: implement this")


def batch_gd(X, y, lr=0.1, epochs=500):
    """Gradient descent on the MSE of add_bias(X) @ w, starting from zeros.
    Return (w, losses) where losses[i] is the MSE before update i."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def minibatch_sgd(X, y, lr=0.05, epochs=50, batch_size=32, seed=0):
    """Mini batch SGD from zeros: each epoch shuffle with rng.permutation (rng created once from seed),
    update on consecutive batches, then record the full data MSE. Return (w, losses)."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def ridge_closed_form(X, y, lam):
    """Ridge weights (intercept first, not penalised): solve (Xbᵀ Xb + lam D) w = Xbᵀ y."""
    # TODO
    raise NotImplementedError("TODO: implement this")


if __name__ == "__main__":
    X, y = ride_data()
    Xtr, Xte, ytr, yte = train_test_split(X, y, 0.2, seed=1)
    mean, std = fit_standardizer(Xtr)
    Ztr, Zte = apply_standardizer(Xtr, mean, std), apply_standardizer(Xte, mean, std)
    w_gd, losses = batch_gd(Ztr, ytr, lr=0.1, epochs=300)
    w_sgd, _ = minibatch_sgd(Ztr, ytr, lr=0.01, epochs=40, batch_size=16, seed=2)
    test_mse = lambda w: np.mean((add_bias(Zte) @ w - yte) ** 2)
    print(f"batch GD   test RMSE {np.sqrt(test_mse(w_gd)):.2f}k VND (loss {losses[0]:.0f} -> {losses[-1]:.1f})")
    print(f"mini batch test RMSE {np.sqrt(test_mse(w_sgd)):.2f}k VND")
    for lam in (0, 10, 1000):
        print(f"ridge λ={lam:<5} weights {ridge_closed_form(Ztr, ytr, lam).round(2)}")
