"""Day 03: Matrices as transformations of 2D points (rows of an (n, 2) array).

Fill in every TODO, then run: python -m pytest -v
"""
import numpy as np

# a little house: square body plus a roof point, listed in order around the outline
HOUSE = np.array([[0, 0], [2, 0], [2, 2], [1, 3], [0, 2]], dtype=float)


def rotation_matrix(degrees):
    """2x2 matrix rotating points anticlockwise by `degrees`."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def scaling_matrix(sx, sy):
    """2x2 matrix scaling x by sx and y by sy."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def shear_matrix(k):
    """2x2 horizontal shear: (x, y) -> (x + k*y, y)."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def apply(M, points):
    """Apply the 2x2 matrix M to every row of points (shape (n, 2)); return shape (n, 2)."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def compose(*matrices):
    """Single matrix equal to applying matrices[0] first, then matrices[1], and so on."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def polygon_area(points):
    """Area of a simple polygon whose corners are listed in order (shoelace formula), as a float."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def translation_matrix(tx, ty):
    """3x3 homogeneous matrix that moves points by (tx, ty)."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def apply_homogeneous(M3, points):
    """Apply a 3x3 homogeneous matrix to (n, 2) points: add a column of ones, multiply, drop it."""
    # TODO
    raise NotImplementedError("TODO: implement this")


if __name__ == "__main__":
    M = compose(rotation_matrix(30), scaling_matrix(2, 1))
    moved = apply(M, HOUSE)
    print("area before:", polygon_area(HOUSE), "after:", round(polygon_area(moved), 3),
          "det:", round(abs(np.linalg.det(M)), 3))
