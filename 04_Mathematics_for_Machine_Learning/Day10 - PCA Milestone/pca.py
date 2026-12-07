"""Day 10 (milestone): Principal Component Analysis from scratch.

Fill in every TODO, then run: python -m pytest -v
"""
import numpy as np

FEATURES = ["cpu_score", "ram_gb", "gpu_score", "weight_kg", "battery_h", "price_mVND"]


def laptop_data(n=200, seed=10):
    """Synthetic laptop specs driven by two hidden factors: performance and portability."""
    rng = np.random.default_rng(seed)
    perf = rng.normal(0, 1, n)
    port = rng.normal(0, 1, n)
    X = np.column_stack([
        6000 + 1500 * perf + rng.normal(0, 300, n),
        16 + 6 * perf + rng.normal(0, 2, n),
        5000 + 2500 * perf - 600 * port + rng.normal(0, 400, n),
        1.9 + 0.3 * perf - 0.4 * port + rng.normal(0, 0.08, n),
        8 - 1.5 * perf + 2.0 * port + rng.normal(0, 0.6, n),
        25 + 9 * perf + 4 * port + rng.normal(0, 2, n),
    ])
    return X


def standardize(X):
    """Return (Z, mean, std) where Z = (X - mean) / std column by column (std with ddof=0)."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def covariance_matrix(X):
    """Sample covariance Xcᵀ Xc / (n - 1) with Xc = X - column means. Do not call np.cov."""
    # TODO
    raise NotImplementedError("TODO: implement this")


class PCA:
    """Principal component analysis with an eigen decomposition of the covariance matrix."""

    def __init__(self, n_components):
        self.n_components = n_components

    def fit(self, X):
        """Learn mean_, components_ (k, d), explained_variance_ (k,) and explained_variance_ratio_ (k,).
        Components are sorted by variance (largest first); flip each row's sign so its largest
        absolute entry is positive. Return self."""
        # TODO
        raise NotImplementedError("TODO: implement this")
        return self

    def transform(self, X):
        """Project X onto the components: (X - mean_) @ components_.T"""
        # TODO
        raise NotImplementedError("TODO: implement this")

    def inverse_transform(self, Z):
        """Map projected data back to the original space."""
        # TODO
        raise NotImplementedError("TODO: implement this")


def components_for(X, target):
    """Smallest number of components whose cumulative explained variance ratio is at least target."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def reconstruction_error(X, k):
    """Mean squared error between X and its reconstruction from k components (float)."""
    # TODO
    raise NotImplementedError("TODO: implement this")


if __name__ == "__main__":
    Z, _, _ = standardize(laptop_data())
    p = PCA(2).fit(Z)
    print("explained variance ratio:", p.explained_variance_ratio_.round(3))
    for i, comp in enumerate(p.components_):
        print(f"PC{i + 1}:", dict(zip(FEATURES, comp.round(2).tolist())))
    print("components for 95%:", components_for(Z, 0.95))
