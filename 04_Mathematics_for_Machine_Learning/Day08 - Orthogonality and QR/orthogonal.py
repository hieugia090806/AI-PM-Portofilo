"""Day 08: Projections, Gram Schmidt, QR and removing a bias direction from embeddings.

Fill in every TODO, then run: python -m pytest -v
"""
import numpy as np

# toy 4D word embeddings; dimension 0 roughly encodes gender, the rest encode meaning
WORDS = ["he", "she", "king", "queen", "doctor", "nurse", "engineer"]
EMBEDDINGS = np.array([
    [1.0, 0.1, 0.0, 0.2],
    [-1.0, 0.1, 0.0, 0.2],
    [0.9, 0.8, 0.1, 0.0],
    [-0.9, 0.8, 0.1, 0.0],
    [0.4, 0.0, 0.9, 0.3],
    [-0.5, 0.0, 0.8, 0.4],
    [0.6, 0.1, 0.7, -0.2],
])


def project_onto(u, v):
    """Projection of u onto the line through v."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def remove_direction(u, v):
    """The part of u orthogonal to v: u - proj_v(u)."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def gram_schmidt(A, tol=1e-10):
    """Orthonormal columns Q spanning the columns of A (modified Gram Schmidt).
    Raise ValueError if a column's remaining norm is below tol."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def is_orthonormal(Q, tol=1e-10):
    """True if Qᵀ Q is the identity (within tol)."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def qr_decompose(A):
    """(Q, R) with A = Q R, using gram_schmidt for Q and R = upper triangle of Qᵀ A."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def least_squares_qr(A, b):
    """Least squares solution of A x ≈ b by solving R x = Qᵀ b."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def debias(embeddings, words, pair=("he", "she")):
    """Return a copy of embeddings where every row has the direction
    embedding[pair[0]] - embedding[pair[1]] removed."""
    # TODO
    raise NotImplementedError("TODO: implement this")


if __name__ == "__main__":
    g = EMBEDDINGS[0] - EMBEDDINGS[1]
    clean = debias(EMBEDDINGS, WORDS)
    for w in ("doctor", "nurse", "engineer"):
        i = WORDS.index(w)
        print(f"{w:9} gender score before {EMBEDDINGS[i] @ g:+.2f}  after {clean[i] @ g:+.2f}")
