# Day 04: Matrix Multiplication in Practice 🌦️

> **Phase 1: Linear Algebra** · ⏱️ 45 to 60 minutes

## What you will learn

Matrix multiplication is the single operation that GPUs are built to do fast. Today you write it yourself with loops (to really see the "row times column" rule), then use it for two real things: a **dense neural network layer** and a **Markov chain** that forecasts Ho Chi Minh City weather.

## Concepts

| Concept | Rule |
|---------|------|
| Shapes | `(n, k) @ (k, m) → (n, m)`; the inner sizes must match |
| Entry | `C[i, j] = Σₜ A[i, t] · B[t, j]` |
| Dense layer | `Y = X @ W + b` (`X`: batch × inputs, `W`: inputs × outputs) |
| Transition matrix | `P[i, j]` = probability of moving from state `i` to state `j`; every row sums to 1 |
| One step | `p_next = p @ P` (row vector of probabilities) |
| n steps | `p @ Pⁿ` (`np.linalg.matrix_power`) |
| Stationary distribution | `π = π @ P`: an eigenvector of `Pᵀ` with eigenvalue 1, scaled to sum to 1 |

## Reading from your library 📚

* **PDA** (Python for Data Analysis), Appendix A *Advanced NumPy* (broadcasting and matrix operations).
* **EMAI**, Ch. 11 *Probability* (Markov chains appear in the section on stochastic processes).

## Your tasks (in `matmul.py`)

1. `matmul_loops(A, B)`: three nested loops, raise `ValueError` if shapes do not fit (no `@` or `np.dot`)
2. `multiplication_count(shape_a, shape_b)`: how many scalar multiplications a product needs
3. `dense_layer(X, W, b)`
4. `is_stochastic(P)`
5. `step(p, P)` and 6. `after_n_steps(p0, P, n)`
7. `stationary_distribution(P)` with `np.linalg.eig`

## How to check your work

```bash
cd "Day04 - Matrix Multiplication in Practice"
python -m pytest -v
python matmul.py
```

<details>
<summary>💡 Hints</summary>

* `np.linalg.eig(P.T)` returns complex numbers; take `.real` and pick the eigenvalue closest to 1 with `np.argmin(np.abs(vals - 1))`.
* `is_stochastic`: use `np.allclose(P.sum(axis=1), 1)` and check there are no negative entries.

</details>

## Stretch goals ⭐

1. Time `matmul_loops` against `@` for 100 × 100 matrices with `time.perf_counter`. How many times faster is NumPy?
2. Estimate the stationary distribution by simulating 10 000 days with `rng.choice` instead.

## Self-check questions

* Is `A @ B` equal to `B @ A`? Give a 2 × 2 example.
* Why does a dense layer with 784 inputs and 128 outputs have 784 × 128 + 128 parameters?
