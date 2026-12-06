"""Day 07: Images are just arrays. A grayscale image is (height, width) uint8 0..255; an RGB image is (h, w, 3).

Fill in every TODO, then run: python -m pytest -v
"""
import numpy as np


def horizontal_gradient(height, width):
    """A uint8 image that goes from 0 (left) to 255 (right): np.linspace(0, 255, width), rounded,
    repeated for every row."""
    # TODO: np.tile or broadcasting with np.zeros((height, 1))
    raise NotImplementedError("TODO: implement this")


def to_grayscale(rgb):
    """Weighted sum 0.299 R + 0.587 G + 0.114 B, rounded, as uint8 (h, w)."""
    # TODO: rgb @ weights
    raise NotImplementedError("TODO: implement this")


def flip_horizontal(img):
    """Mirror left to right."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def rotate_90(img):
    """Rotate 90 degrees counter-clockwise (np.rot90)."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def crop_center(img, size):
    """The central size x size square (assume size <= both sides). Top-left corner: ((h - size) // 2, (w - size) // 2)."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def adjust_brightness(img, delta):
    """Add delta to every pixel without overflow: compute in int, clip to 0..255, return uint8."""
    # TODO: np.clip(img.astype(int) + delta, 0, 255)
    raise NotImplementedError("TODO: implement this")


def threshold(img, t):
    """Black and white: 255 where pixel >= t, else 0 (uint8)."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def normalise(img):
    """float32 image with values in 0..1 (divide by 255) - the input format neural networks expect."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def box_blur(img):
    """3x3 mean blur of a grayscale image, same shape, rounded, uint8.

    Pad the image by 1 pixel with mode='edge' (np.pad), add the 9 shifted (h, w) windows and divide by 9.
    """
    # TODO
    raise NotImplementedError("TODO: implement this")


def histogram(img):
    """How many pixels have each value 0..255: shape (256,). Use np.bincount on the flattened image."""
    # TODO
    raise NotImplementedError("TODO: implement this")


if __name__ == "__main__":
    g = horizontal_gradient(4, 8)
    print(g)
    print(threshold(g, 128))
