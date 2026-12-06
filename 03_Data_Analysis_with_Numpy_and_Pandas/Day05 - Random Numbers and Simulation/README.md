# Day 05: Random Numbers and Simulation 🎲

> **Phase 1: NumPy** · ⏱️ 45 minutes

## What you will learn

Randomness drives a lot of data science: simulations, A/B tests, bootstrapping, shuffling data into train and test sets, initialising neural network weights. Today you learn to make randomness **reproducible** with seeds.

## Concepts

| Concept | Example |
|---------|---------|
| Modern generator | `rng = np.random.default_rng(42)` (prefer this to the old `np.random.seed`) |
| Same seed, same numbers | two generators with seed 42 produce identical sequences |
| Integers | `rng.integers(1, 7, size=10)` (7 is excluded) |
| Uniform 0 to 1 | `rng.random(5)` |
| Normal distribution | `rng.normal(loc=0, scale=1, size=5)` |
| Sample from data | `rng.choice(data, size=100, replace=True)` |
| Shuffle indices | `rng.permutation(n)` |
| Count values | `np.bincount(ints, minlength=13)` |
| Percentiles | `np.percentile(a, [2.5, 97.5])` |

⚠️ To get **the same numbers as the tests**, make the calls exactly as each docstring says (same order, same `size`). Two `rng.random(n)` calls are not the same as one `rng.random(2 * n)`.

## Your tasks (in `simulation.py`)

1. `make_rng(seed)`.
2. `roll_dice(rng, n_rolls, n_dice=2)`: sums of dice rolls.
3. `sum_probabilities(sums)`: probability of each total 2 to 12. With many rolls it approaches the theory (7 is most likely, at 1/6).
4. `estimate_pi(rng, n)`: throw random points into a square and count those inside the circle.
5. `simulate_ab_test(rng, n_visitors, rate_a, rate_b)`: conversions, observed rates and lift.
6. `bootstrap_mean_ci(rng, data)`: a 95% confidence interval for average delivery time, without any formula.
7. `train_test_indices(rng, n, test_fraction)`: the random split behind every ML evaluation.

## How to check your work

```bash
cd "Day05 - Random Numbers and Simulation"
python -m pytest -v
python simulation.py
```

<details>
<summary>💡 Hints</summary>

* A boolean array's `.mean()` is the share of `True` values.
* `np.percentile(means, [2.5, 97.5])` returns both bounds at once.

</details>

## Stretch goals ⭐

1. Run the A/B simulation 1,000 times: in how many runs does B look **worse** than A even though it is truly better? That is the risk of a small test.
2. Plot the dice probabilities with matplotlib and add the theoretical values.

## Self-check questions

* Why must ML experiments fix their random seeds?
* What does the bootstrap assume about the data you resample?
