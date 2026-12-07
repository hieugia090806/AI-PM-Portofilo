# Day 22: Central Limit Theorem 🛵

> **Phase 3: Probability and Statistics** · ⏱️ 45 to 60 minutes

## What you will learn

Delivery times are skewed: most orders are quick, a few take forever. Yet the **average** delivery time over many orders behaves like a beautiful bell curve. That is the **Central Limit Theorem**, and it is the reason we can put error bars on almost any estimate, including a model's accuracy on a test set. Today you watch the **Law of Large Numbers** and the CLT happen in simulation, compute standard errors and 95% confidence intervals, and verify that "95%" really means 95%.

## Concepts

| Concept | Formula |
|---------|---------|
| Law of Large Numbers | the running mean `(x₁ + ... + xₙ) / n` settles at the true mean |
| Central Limit Theorem | the mean of `n` draws is roughly `Normal(μ, σ / √n)` for large `n`, whatever the original distribution |
| Standard error | `SE = s / √n` with `s` the sample standard deviation (`ddof=1`) |
| 95% confidence interval | `x̄ ± 1.96 · SE` |
| Coverage | the fraction of repeated experiments whose interval contains the true mean (should be close to 0.95) |
| Skewness | `mean(((x − x̄) / sd)³)` (sd with `ddof=0`): 0 for a symmetric distribution |

## Reading from your library 📚

* **IMS**, Ch. 5 *Consistency and Limiting Distributions* (the Law of Large Numbers and the Central Limit Theorem) and Ch. 4 (confidence intervals).
* **ESL**, Sec. 7.11 (bootstrap and the variability of estimates; a preview of Day 24).

## Your tasks (in `clt.py`)

1. `running_mean(x)`
2. `sample_means(sampler, sample_size, n_samples, seed)`
3. `standard_error(x)`
4. `confidence_interval(x, z)`: return `(low, high)`
5. `coverage(sampler, true_mean, sample_size, trials, seed)`
6. `skewness(x)`

## How to check your work

```bash
cd "Day22 - Central Limit Theorem"
python -m pytest -v
python clt.py
```

<details>
<summary>💡 Hints</summary>

* `running_mean`: `np.cumsum(x) / np.arange(1, len(x) + 1)`.
* `sample_means`: draw everything at once with `sampler(rng, (n_samples, sample_size))` and average each row.
* `coverage`: draw `(trials, sample_size)` at once, compute every row's interval with vector operations, count hits.

</details>

## Stretch goals ⭐

1. Plot histograms of `sample_means` for `sample_size = 1, 5, 30` next to each other. Watch the skew disappear.
2. A model gets 870 of 1000 test images right. Give a 95% interval for its true accuracy (each prediction is a Bernoulli draw).

## Self-check questions

* To halve the width of a confidence interval, how many more samples do you need?
* Why does coverage fall below 95% for tiny samples from a skewed distribution?
