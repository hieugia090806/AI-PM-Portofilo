# Day 07: Images as Arrays 🖼️

> **Phase 1: NumPy** · ⏱️ 45 minutes

## What you will learn

To a computer, a photo is just a NumPy array: a grayscale image is `(height, width)`, a colour image is `(height, width, 3)` for red, green and blue, and each value is a `uint8` from 0 to 255. Today you write image filters with pure NumPy. That is exactly how images are prepared for computer vision models (useful for your facial recognition project!).

## Concepts

| Concept | Example |
|---------|---------|
| Pixel | `img[row, col]` or `img[row, col, channel]` |
| `uint8` range | 0 to 255; `np.uint8(250) + 10` **wraps around** to `4`! |
| Safe arithmetic | convert first: `img.astype(np.int16) + 30`, then `np.clip(..., 0, 255)` |
| Flip / rotate | `img[:, ::-1]`, `np.rot90(img)` |
| Crop | slicing: `img[top:top + s, left:left + s]` |
| Weighted channel sum | `rgb @ np.array([0.299, 0.587, 0.114])` |
| Conditional values | `np.where(img >= t, 255, 0)` |
| Padding | `np.pad(img, 1, mode="edge")` |
| Count values | `np.bincount(img.ravel(), minlength=256)` |

## Your tasks (in `image_ops.py`)

1. `horizontal_gradient(h, w)`: a black-to-white image built with NumPy alone.
2. `to_grayscale(rgb)`: the standard luminance formula.
3. `flip_horizontal(img)` and 4. `rotate_90(img)`.
5. `crop_center(img, size)`: works for grayscale and RGB.
6. `adjust_brightness(img, delta)`: without the uint8 wrap-around bug.
7. `threshold(img, t)`: black and white.
8. `normalise(img)`: `float32` in `0..1`, the input format of neural networks.
9. `box_blur(img)`: a 3×3 average filter (a tiny convolution, the operation inside CNNs).
10. `histogram(img)`.

## How to check your work

```bash
cd "Day07 - Images as Arrays"
python -m pytest -v
```

Want to see real pictures? `pip install pillow`, then `np.array(Image.open("photo.jpg"))` gives you an array, and `Image.fromarray(result).save("out.png")` saves one.

<details>
<summary>💡 Hints</summary>

* `box_blur`: the window starting at offset `(dy, dx)` is `p[dy:dy + h, dx:dx + w]`; add the 9 windows together. A loop over the 9 **offsets** is fine (it is not a loop over pixels).
* `crop_center`: `img.shape[:2]` works for both 2D and 3D images.

</details>

## Stretch goals ⭐

1. Edge detection: `np.abs(np.diff(img.astype(int), axis=1))`.
2. Load a real photo with Pillow and apply all your filters.

## Self-check questions

* What is `np.uint8(200) + np.uint8(100)` and why?
* Why do neural networks prefer inputs scaled to `0..1` rather than `0..255`?
