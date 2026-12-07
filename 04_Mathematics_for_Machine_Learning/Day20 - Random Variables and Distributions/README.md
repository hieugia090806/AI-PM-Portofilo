# Day 20: Random Variables and Distributions 📞

> **Phase 3: Probability and Statistics** · ⏱️ 45 to 60 minutes

## What you will learn

A handful of distributions describe a surprising amount of the world: **binomial** (how many of `n` customers click), **Poisson** (how many calls arrive per hour), **normal** (heights, measurement noise, and, thanks to Day 22, averages of almost anything). Today you implement their formulas yourself, compute means and variances, and answer business questions for a call centre and a factory.

## Concepts

| Distribution | Formula | Mean | Variance |
|--------------|---------|------|----------|
| Binomial(`n`, `p`) | `C(n, k) pᵏ (1 − p)ⁿ⁻ᵏ` | `n p` | `n p (1 − p)` |
| Poisson(`λ`) | `e^(−λ) λᵏ / k!` | `λ` | `λ` |
| Normal(`μ`, `σ`) density | `exp(−(x − μ)² / 2σ²) / (σ √(2π))` | `μ` | `σ²` |
| Normal CDF | `½ (1 + erf((x − μ) / (σ √2)))` |  |  |

| Discrete random variable | Formula |
|--------------------------|---------|
| Expectation | `E[X] = Σ xᵢ pᵢ` |
| Variance | `Var[X] = Σ (xᵢ − E[X])² pᵢ` |

## Reading from your library 📚

* **IMS**, Ch. 1 (random variables, expectation) and Ch. 3 *Some Special Distributions* (binomial, Poisson, normal).
* **EMAI**, Ch. 11 *Probability* (common distributions in AI).

## Your tasks (in `distributions.py`)

1. `binomial_pmf(k, n, p)` with `math.comb`
2. `binomial_tail(k, n, p)`: `P(X ≥ k)`
3. `poisson_pmf(k, lam)`
4. `normal_pdf(x, mu, sigma)` and 5. `normal_cdf(x, mu, sigma)` with `math.erf`
6. `expectation(values, probs)` and 7. `variance(values, probs)`
8. `calls_needing_extra_staff(lam, capacity)`: `P(calls > capacity)` in one hour

## How to check your work

```bash
cd "Day20 - Random Variables and Distributions"
python -m pytest -v
python distributions.py
```

<details>
<summary>💡 Hints</summary>

* `math.erf` works on single numbers; use `np.vectorize(math.erf)` if you want arrays (the tests only use numbers for the CDF).
* `calls_needing_extra_staff` is `1 − Σ_{k=0}^{capacity} poisson_pmf(k, lam)`.

</details>

## Stretch goals ⭐

1. Draw 100 000 samples with `rng.binomial`, `rng.poisson`, `rng.normal` and compare their histograms with your formulas.
2. Show numerically that Binomial(`n = 1000`, `p = 0.004`) is almost Poisson(4). Why?

## Self-check questions

* Which distribution fits "number of defective phones in a box of 50"? And "number of app crashes per day"?
* Why can a Poisson variable never be negative, but a normal one can?
