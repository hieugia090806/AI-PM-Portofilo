"""Tests for Day 07. Run: python -m pytest -v"""
import numpy as np
import pytest

import image_ops as m
from checker import Expected

E = Expected(__file__)


@pytest.fixture
def rgb():
    rng = np.random.default_rng(7)
    img = rng.integers(0, 256, size=(12, 16, 3), dtype=np.uint8)
    img[3:9, 4:12] = [220, 40, 40]          # a red rectangle
    return img


@pytest.fixture
def gray(rgb):
    # computed here (not with your function) so every test can run on its own
    return np.round(rgb.astype(float) @ np.array([0.299, 0.587, 0.114])).astype(np.uint8)


def test_gradient():
    g = m.horizontal_gradient(3, 6)
    assert g.shape == (3, 6) and g.dtype == np.uint8
    assert g[0].tolist() == [0, 51, 102, 153, 204, 255] and (g[0] == g[2]).all()


def test_grayscale(rgb):
    gray = m.to_grayscale(rgb)
    assert gray.shape == (12, 16) and gray.dtype == np.uint8
    assert gray[5, 6] == round(0.299 * 220 + 0.587 * 40 + 0.114 * 40)
    E.check("grayscale", gray)


def test_flip_and_rotate(gray):
    assert (m.flip_horizontal(gray)[:, 0] == gray[:, -1]).all()
    assert m.rotate_90(gray).shape == (16, 12)
    E.check("rotate_90", m.rotate_90(gray))


def test_crop_center(gray):
    c = m.crop_center(gray, 6)
    assert c.shape == (6, 6)
    E.check("crop_center", c)
    assert m.crop_center(np.zeros((10, 10, 3)), 4).shape == (4, 4, 3)


def test_brightness_does_not_overflow():
    img = np.array([[250, 10], [128, 0]], dtype=np.uint8)
    assert m.adjust_brightness(img, 20).tolist() == [[255, 30], [148, 20]]
    assert m.adjust_brightness(img, -20).tolist() == [[230, 0], [108, 0]]
    assert m.adjust_brightness(img, 20).dtype == np.uint8


def test_threshold(gray):
    t = m.threshold(gray, 128)
    assert set(np.unique(t).tolist()) <= {0, 255} and t.dtype == np.uint8
    E.check("threshold", t)


def test_normalise(gray):
    n = m.normalise(gray)
    assert n.dtype == np.float32 and 0 <= n.min() and n.max() <= 1


def test_box_blur(gray):
    b = m.box_blur(gray)
    assert b.shape == gray.shape and b.dtype == np.uint8
    flat = np.full((5, 5), 100, dtype=np.uint8)
    assert (m.box_blur(flat) == 100).all()
    E.check("box_blur", b)


def test_histogram(gray):
    h = m.histogram(gray)
    assert h.shape == (256,) and h.sum() == gray.size
    E.check("histogram_nonzero", np.flatnonzero(h))
