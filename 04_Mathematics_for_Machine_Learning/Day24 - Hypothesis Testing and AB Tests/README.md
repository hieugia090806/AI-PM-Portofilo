# Day 24: Hypothesis Testing and A/B Tests 🧪

> **Phase 3: Probability and Statistics** · ⏱️ 45 to 60 minutes

## What you will learn

Your new recommendation model lifts click rate from 5.0% to 5.6%. Real improvement, or luck? **Hypothesis tests** answer that. Today you implement the classic **two proportion z test**, two computer powered alternatives that need almost no formulas (**permutation test** and **bootstrap confidence interval**), and the sample size calculation every A/B test should start with. These are the tools used to decide whether one ML model is really better than another.

## Concepts

| Concept | Formula / idea |
|---------|----------------|
| Null hypothesis `H₀` | "no difference" |
| p value | probability of a result at least this extreme **if `H₀` were true** |
| Pooled rate | `p = (x_A + x_B) / (n_A + n_B)` |
| z statistic | `z = (p̂_B − p̂_A) / sqrt(p (1 − p) (1/n_A + 1/n_B))` |
| Two sided p value | `2 (1 − Φ(|z|))` |
| Permutation test | shuffle the group labels many times; p = fraction of shuffles with a difference at least as large as the real one |
| Bootstrap CI | resample the data with replacement many times, take the 2.5th and 97.5th percentiles of the statistic |
| Sample size per group | `n = (z_{α/2} + z_β)² (p₁(1 − p₁) + p₂(1 − p₂)) / (p₁ − p₂)²` (round up) |

## Reading from your library 📚

* **IMS**, Ch. 4 *Some Elementary Statistical Inferences* (tests of hypotheses, the bootstrap and permutation style tests).
* **ESL**, Sec. 7.11 *Bootstrap Methods*.

## Your tasks (in `ab_testing.py`)

1. `normal_cdf(z)` (reuse your Day 20 idea)
2. `two_proportion_ztest(x_a, n_a, x_b, n_b)`: return `(z, p_value)`
3. `permutation_test(a, b, n_perm, seed)`: two sided p value for the difference in means
4. `bootstrap_ci(x, stat, n_boot, alpha, seed)`
5. `sample_size(p1, p2, z_alpha, z_beta)`
6. `decide(p_value, alpha)`: `"significant"` or `"not significant"`

## How to check your work

```bash
cd "Day24 - Hypothesis Testing and AB Tests"
python -m pytest -v
python ab_testing.py
```

<details>
<summary>💡 Hints</summary>

* Permutation: `pooled = np.concatenate([a, b])`; each round `rng.permutation(pooled)`, split at `len(a)`, compare `abs(mean_b − mean_a)` with the observed one (`>=`).
* Bootstrap: `rng.choice(x, size=len(x), replace=True)`, then `np.percentile(stats, [100 * alpha / 2, 100 * (1 − alpha / 2)])`.

</details>

## Stretch goals ⭐

1. Run 1 000 fake A/B tests where A and B are **identical**. About how many come out "significant" at 5%? (This is why peeking at results daily is dangerous.)
2. Compare two models' test accuracies with a permutation test on their per example correctness.

## Self-check questions

* Does p = 0.03 mean "a 3% chance that `H₀` is true"? (No. Explain why.)
* Why does detecting a smaller improvement need a much larger sample?
