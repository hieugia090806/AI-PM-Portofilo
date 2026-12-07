# Day 01: Vectors as Data 🎵

> **Phase 1: Linear Algebra** · ⏱️ 45 to 60 minutes

## What you will learn

In machine learning every example is a **vector**: a song, a customer, an image, a sentence embedding. Today you treat songs as vectors of audio features and build the basic tools (dot product, length, distance, angle) that every model uses later. You implement them yourself with plain NumPy element operations so the formulas stop being magic.

## Concepts

| Concept | Formula | NumPy idea |
|---------|---------|-----------|
| Linear combination | `w1·v1 + w2·v2 + ...` | weights times rows, then sum |
| Dot product | `u · v = Σ uᵢ vᵢ` | `np.sum(u * v)` |
| p norm (length) | `‖v‖ₚ = (Σ |vᵢ|ᵖ)^(1/p)`; `p = ∞` gives `max |vᵢ|` | `np.abs`, `**`, `np.max` |
| Euclidean distance | `‖u − v‖₂` | straight line |
| Manhattan distance | `‖u − v‖₁` | city blocks |
| Unit vector | `v / ‖v‖` | direction only |
| Angle | `cos θ = (u · v) / (‖u‖ ‖v‖)` | `np.degrees(np.arccos(...))` |
| Centroid | mean of the rows | `points.mean(axis=0)` |

```
song = [energy, danceability, acousticness, valence]   ← one vector, 4 dimensions
```

## Reading from your library 📚

* **EMAI** (Essential Math for AI), Ch. 2 *Data, Data, Data*: how real data becomes vectors and features.
* 3Blue1Brown, *Essence of Linear Algebra*, episodes 1 and 9 (vectors, dot products).

## Your tasks (in `vectors.py`)

1. `linear_combination(vectors, weights)`
2. `dot(u, v)` without `np.dot` or `@` (a test checks this)
3. `p_norm(v, p=2)`, including `p = np.inf`
4. `euclidean_distance(u, v)` and 5. `manhattan_distance(u, v)` (reuse `p_norm`)
6. `unit_vector(v)`: raise `ValueError` for the zero vector
7. `angle_degrees(u, v)`
8. `nearest(query, items)`: index of the closest row (Euclidean)

## How to check your work

```bash
cd "Day01 - Vectors as Data"
python -m pytest -v
python vectors.py
```

<details>
<summary>💡 Hints</summary>

* Rounding can push a cosine to `1.0000000002`; `np.clip(c, -1, 1)` before `arccos` avoids `nan`.
* `nearest`: compute all distances at once with `np.sqrt(((items - query) ** 2).sum(axis=1))`.

</details>

## Stretch goals ⭐

1. Plot two 2D vectors and their sum with `matplotlib.pyplot.quiver`.
2. Which distance ranks the songs differently? Find a query where Euclidean and Manhattan disagree.

## Self-check questions

* Why can two songs be far apart in Euclidean distance but have a 0° angle?
* What happens to distances if one feature (for example tempo in BPM) is 100 times larger than the others?
