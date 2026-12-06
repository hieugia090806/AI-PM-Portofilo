# Day 01: NumPy Arrays 101 🔢

> **Phase 1: NumPy** · ⏱️ 45 minutes

## What you will learn

NumPy is the foundation of the whole Python data and AI stack: pandas, scikit-learn, PyTorch and TensorFlow are all built on its **ndarray**. Today you create arrays, inspect them and change their shape.

## Concepts

| Concept | Example |
|---------|---------|
| Import convention | `import numpy as np` |
| From a list | `np.array([[1, 2], [3, 4]])` |
| Type of the elements | `a.dtype`: `int64`, `float64`, `bool`... one type for the whole array |
| Shape and dimensions | `a.shape` is `(2, 2)`, `a.ndim` is `2`, `a.size` is `4` |
| Ready-made arrays | `np.zeros((3, 4))`, `np.ones(5)`, `np.eye(3)` |
| Ranges | `np.arange(0, 10, 2)` (step) and `np.linspace(0, 1, 5)` (number of points) |
| Reshape | `a.reshape(-1, 7)` (`-1` means "work it out for me") |
| Combine | `np.column_stack`, `np.vstack`, `np.hstack`, `np.concatenate` |

### Why not just Python lists?

A list stores pointers to separate Python objects. An array stores raw numbers side by side in memory, so NumPy can process millions of them in C, often 10 to 100 times faster, with no Python loop.

## Your tasks (in `arrays101.py`)

1. `to_array(values)`: nested list → `float64` array.
2. `describe_array(a)`: dict with `shape`, `ndim`, `size` and `dtype` (as text).
3. `empty_score_grid(n_students, n_units)`: integer zeros.
4. `even_numbers(n)`: the first `n` even numbers with `np.arange`.
5. `grade_boundaries()`: `[0, 10, ..., 100]` with `np.linspace`.
6. `reshape_weekly(daily)`: shape `(n_weeks, 7)`; `ValueError` if the length is not a multiple of 7.
7. `combine_units(unit_a, unit_b)`: two 1D arrays side by side, shape `(n, 2)`.
8. `sum_of_squares(n)`: `0² + 1² + ... + (n-1)²` without a loop, returned as a Python `int`.

## How to check your work

```bash
cd "Day01 - NumPy Arrays 101"
python -m pytest -v
python arrays101.py
```

<details>
<summary>💡 Hints</summary>

* `str(a.dtype)` gives `'float64'`.
* `sum_of_squares(100_000)` is a big number: use `np.arange(n, dtype=np.int64)` so it does not overflow on Windows, where the default integer used to be 32 bit.

</details>

## Stretch goals ⭐

1. Time `sum(i * i for i in range(10_000_000))` against the NumPy version with `time.perf_counter()`.
2. What does `np.array([1, 2.5, "3"])` produce? Look at the dtype.

## Self-check questions

* Why must every element of an array have the same type?
* What is the difference between `np.arange(0, 1, 0.25)` and `np.linspace(0, 1, 5)`?
