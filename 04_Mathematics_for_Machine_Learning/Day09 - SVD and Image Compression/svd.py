"""Day 09: Low rank approximation with the SVD, applied to image compression.

Fill in every TODO, then run: python -m pytest -v
"""
import numpy as np


def make_image(size=64):
    """A synthetic grayscale picture (values 0..1): sky gradient, a sun, a hill and a little noise."""
    y, x = np.mgrid[0:size, 0:size] / size
    img = 0.3 + 0.5 * y                                         # sky gets brighter towards the bottom
    img[(x - 0.7) ** 2 + (y - 0.25) ** 2 < 0.012] = 1.0         # sun
    img[y > 0.65 + 0.1 * np.sin(6 * x)] = 0.15                  # hill
    rng = np.random.default_rng(9)
    return np.clip(img + rng.normal(0, 0.02, img.shape), 0, 1)


def low_rank(A, k):
    """Best rank k approximation of A using the first k singular triplets."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def energy_kept(s, k):
    """Fraction of Σ s² carried by the first k singular values (float)."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def rank_for_energy(s, target):
    """Smallest k whose energy_kept is at least target (allow 1e-12 rounding slack)."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def compression_ratio(shape, k):
    """k (m + n + 1) / (m n) for an m x n matrix (float)."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def relative_error(A, A_k):
    """‖A - A_k‖_F / ‖A‖_F as a float."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def compress(image, target=0.99):
    """Return (approximation, k) using the smallest k that keeps `target` of the energy."""
    # TODO
    raise NotImplementedError("TODO: implement this")


if __name__ == "__main__":
    img = make_image()
    for target in (0.9, 0.99, 0.999):
        approx, k = compress(img, target)
        print(f"keep {target:.1%} energy: k={k:2}, storage {compression_ratio(img.shape, k):.0%}, "
              f"error {relative_error(img, approx):.3f}")
