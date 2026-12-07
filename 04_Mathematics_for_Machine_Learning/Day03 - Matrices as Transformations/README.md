# Day 03: Matrices as Transformations 🎮

> **Phase 1: Linear Algebra** · ⏱️ 45 to 60 minutes

## What you will learn

A matrix is not just a table of numbers: it is a **function that moves points**. Game engines, image augmentation (rotate, zoom, shear a photo before training a CNN) and every neural network layer are matrix transformations. Today you build a small 2D transformation toolkit and move a house shaped polygon around.

## Concepts

| Matrix | Effect |
|--------|--------|
| `[[cos θ, −sin θ], [sin θ, cos θ]]` | rotate by θ anticlockwise |
| `[[sx, 0], [0, sy]]` | scale |
| `[[1, k], [0, 1]]` | horizontal shear |
| `M2 @ M1` | do `M1` **first**, then `M2` (order matters!) |
| `abs(det(M))` | how much areas are multiplied |
| `[[1, 0, tx], [0, 1, ty], [0, 0, 1]]` | translation using homogeneous coordinates `(x, y, 1)` |

Points are stored as rows: `points` has shape `(n, 2)`, so `points @ M.T` transforms all of them at once.

Shoelace formula for a polygon's area: `½ |Σ (xᵢ yᵢ₊₁ − xᵢ₊₁ yᵢ)|`.

## Reading from your library 📚

* **EMAI**, Ch. 5 *Convolutional Neural Networks and Computer Vision* (images, linear transformations and why they matter in vision).
* 3Blue1Brown, *Essence of Linear Algebra*, episodes 3, 4 and 6 (linear transformations, composition, determinant).

## Your tasks (in `transforms.py`)

1. `rotation_matrix(degrees)`  2. `scaling_matrix(sx, sy)`  3. `shear_matrix(k)`
4. `apply(M, points)`
5. `compose(*matrices)`: the first matrix given is applied first
6. `polygon_area(points)` (shoelace)
7. `translation_matrix(tx, ty)` and 8. `apply_homogeneous(M3, points)`

## How to check your work

```bash
cd "Day03 - Matrices as Transformations"
python -m pytest -v
python transforms.py
```

<details>
<summary>💡 Hints</summary>

* `compose(A, B, C)` should return `C @ B @ A`. `functools.reduce` or a simple loop works.
* Shoelace: `x, y = points[:, 0], points[:, 1]`, then use `np.roll(x, -1)` for `xᵢ₊₁`.
* Homogeneous: add a column of ones, multiply, drop the last column.

</details>

## Stretch goals ⭐

1. Plot the original and transformed house with matplotlib (`plt.fill`).
2. Write `augment(image_points, rng)` that applies a random small rotation and scale, like data augmentation for CNNs.

## Self-check questions

* Why can translation not be written as a 2 × 2 matrix?
* What does a transformation with determinant 0 do to the house?
