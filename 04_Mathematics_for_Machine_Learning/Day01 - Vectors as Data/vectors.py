"""Day 01: Vectors as data. Songs are vectors of audio features.

Fill in every TODO, then run: python -m pytest -v
"""
import numpy as np

# energy, danceability, acousticness, valence (all between 0 and 1)
SONGS = np.array([
    [0.90, 0.80, 0.05, 0.85],   # 0 upbeat pop
    [0.85, 0.75, 0.10, 0.80],   # 1 another pop hit
    [0.20, 0.30, 0.90, 0.25],   # 2 sad acoustic ballad
    [0.95, 0.40, 0.02, 0.30],   # 3 heavy rock
    [0.30, 0.35, 0.85, 0.60],   # 4 happy acoustic
])
NAMES = ["upbeat pop", "pop hit", "acoustic ballad", "heavy rock", "happy acoustic"]


def linear_combination(vectors, weights):
    """Return w0*vectors[0] + w1*vectors[1] + ... (vectors is (k, d), weights is (k,)).

    Example: a playlist "mood" that is 70% song 0 and 30% song 2."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def dot(u, v):
    """Dot product Σ u_i v_i as a Python float. Do NOT use np.dot or the @ operator."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def p_norm(v, p=2):
    """The p norm (Σ |v_i|^p)^(1/p) as a float. p=np.inf means max |v_i|."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def euclidean_distance(u, v):
    """Straight line distance ‖u - v‖₂ (use p_norm)."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def manhattan_distance(u, v):
    """City block distance ‖u - v‖₁ (use p_norm)."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def unit_vector(v):
    """v scaled to length 1. Raise ValueError if v is the zero vector."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def angle_degrees(u, v):
    """Angle between u and v in degrees (float). Clip the cosine to [-1, 1] before arccos."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def nearest(query, items):
    """Index (int) of the row of `items` closest to `query` in Euclidean distance."""
    # TODO
    raise NotImplementedError("TODO: implement this")


if __name__ == "__main__":
    mood = linear_combination(SONGS[[0, 2]], [0.7, 0.3])
    print("70/30 mood vector:", mood.round(3))
    print("closest song to that mood:", NAMES[nearest(mood, SONGS)])
    print("angle pop vs ballad:", round(angle_degrees(SONGS[0], SONGS[2]), 1), "degrees")
