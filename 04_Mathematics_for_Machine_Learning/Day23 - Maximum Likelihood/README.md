# Day 23: Maximum Likelihood 🎯

> **Phase 3: Probability and Statistics** · ⏱️ 45 to 60 minutes

## What you will learn

Where do loss functions come from? Almost all of them are **negative log likelihoods**. **Maximum likelihood estimation (MLE)** picks the parameters that make the observed data most probable. Mean squared error is the MLE for Gaussian noise, and binary cross entropy (the loss of logistic regression and of every classifier's last layer) is the MLE for yes/no data. Today you derive estimates for several distributions, confirm them numerically, and prove the cross entropy link in code.

## Concepts

| Model | Log likelihood of data `x₁..xₙ` | MLE |
|-------|---------------------------------|-----|
| Normal(`μ`, `σ`) | `Σ [−½ log(2πσ²) − (xᵢ − μ)² / 2σ²]` | `μ̂ = mean`, `σ̂ = std (ddof=0)` |
| Bernoulli(`p`) | `Σ [yᵢ log p + (1 − yᵢ) log(1 − p)]` | `p̂ = mean(y)` |
| Poisson(`λ`) | `Σ [xᵢ log λ − λ − log xᵢ!]` | `λ̂ = mean` |
| Exponential(rate `r`) | `Σ [log r − r xᵢ]` | `r̂ = 1 / mean` |

* Why logs? Products of many small probabilities underflow to 0; sums of logs do not, and the maximum is in the same place.
* **Binary cross entropy** `BCE = −mean[y log p + (1 − y) log(1 − p)]` is exactly the Bernoulli negative log likelihood divided by `n`.

## Reading from your library 📚

* **IMS**, Ch. 6 *Maximum Likelihood Methods*.
* **ESL**, Sec. 8.2.2 *Maximum Likelihood Inference* and Sec. 4.4.1 (logistic regression fitted by maximum likelihood).

## Your tasks (in `mle.py`)

1. `normal_log_likelihood(x, mu, sigma)`  2. `normal_mle(x)`: `(mu, sigma)`
3. `bernoulli_log_likelihood(y, p)` and 4. `binary_cross_entropy(y, p)` (clip `p` to `[1e-12, 1 − 1e-12]`)
5. `poisson_log_likelihood(x, lam)` with `math.lgamma(k + 1)` for `log k!`
6. `grid_search_mle(log_lik, grid)`: the grid value with the highest log likelihood
7. `exponential_mle(x)`

## How to check your work

```bash
cd "Day23 - Maximum Likelihood"
python -m pytest -v
python mle.py
```

<details>
<summary>💡 Hints</summary>

* Use `np.log` on arrays and sum. `np.vectorize(math.lgamma)` or a list comprehension handles `log k!`.
* `grid_search_mle`: compute `[log_lik(v) for v in grid]` and take the argmax.

</details>

## Stretch goals ⭐

1. Plot the Poisson log likelihood over the grid and mark the mean. It is a smooth hill with its top exactly at the mean.
2. Show on paper that maximising the Gaussian log likelihood over `μ` is the same as minimising the squared error.

## Self-check questions

* Why do we usually minimise the **negative** log likelihood instead of maximising the likelihood?
* Why is the MLE of `σ` (with `ddof=0`) slightly too small on average?
