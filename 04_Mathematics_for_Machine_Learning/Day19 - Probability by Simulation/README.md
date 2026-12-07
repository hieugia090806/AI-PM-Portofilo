# Day 19: Probability by Simulation 🎲

> **Phase 3: Probability and Statistics** · ⏱️ 45 to 60 minutes

## What you will learn

Machine learning models output probabilities, and data is noisy, so probability is the language of ML. The best way to build intuition is to **simulate**: if you can write the random experiment in code, you can estimate any probability by running it many times. Today you check simulations against exact answers (the birthday paradox), compute joint, marginal and conditional probabilities from survey data, test independence, and settle the Monty Hall argument for good.

## Concepts

| Concept | Formula |
|---------|---------|
| Estimate by simulation | `P(A) ≈ (number of trials where A happens) / (number of trials)` |
| Birthday (exact) | `P(shared) = 1 − Π_{i=0}^{k−1} (365 − i) / 365` |
| Joint | `P(A, B)` = count / total |
| Marginal | `P(A) = Σ_B P(A, B)` (sum a row or column) |
| Conditional | `P(A | B) = P(A, B) / P(B)` |
| Independence | `P(A, B) = P(A) P(B)` for every cell, i.e. the joint table equals the outer product of its marginals |

## Reading from your library 📚

* **IMS** (Introduction to Mathematical Statistics, Hogg, McKean, Craig), Ch. 1 *Probability and Distributions*, sections on conditional probability and independence.
* **EMAI**, Ch. 11 *Probability*.

## Your tasks (in `probability.py`)

1. `estimate_probability(sampler, event, n, seed)`
2. `birthday_exact(k)` and 3. `birthday_simulated(k, trials, seed)`
4. `joint(counts)`  5. `marginals(P)`: `(row_marginal, column_marginal)`
6. `conditional_rows_given_columns(P)`: `P(row | column)`
7. `are_independent(P, tol)`
8. `monty_hall(switch, trials, seed)`: the fraction of games won

## How to check your work

```bash
cd "Day19 - Probability by Simulation"
python -m pytest -v
python probability.py
```

<details>
<summary>💡 Hints</summary>

* `sampler(rng, n)` returns `n` samples; `event(samples)` returns a boolean array; the estimate is its mean.
* Birthday simulation: `rng.integers(0, 365, size=(trials, k))`, sort each row and look for equal neighbours (`np.diff(..., axis=1) == 0`).
* Monty Hall without loops: if you switch, you win exactly when your first pick was **wrong**.

</details>

## Stretch goals ⭐

1. Plot `birthday_exact(k)` for `k = 1..60`. Where does it cross 50%?
2. Simulate how many times you must roll a die until all six faces appear (the coupon collector problem). Compare with `6 · (1 + 1/2 + ... + 1/6)`.

## Self-check questions

* Why does the simulation error shrink only like `1 / √n`?
* In the ad survey, is "saw the ad" independent of "bought"? What would that mean for the marketing team?
