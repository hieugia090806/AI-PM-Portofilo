# Day 21: Bayes' Theorem 🩺

> **Phase 3: Probability and Statistics** · ⏱️ 45 to 60 minutes

## What you will learn

**Bayes' theorem** tells you how to update a belief when evidence arrives: `posterior ∝ likelihood × prior`. It explains why a positive result on a 95% accurate test for a rare disease is still probably a false alarm, it is the engine of spam filters (Day 25), and it gives a natural way to run A/B tests: keep a full probability distribution over each conversion rate. Today you do all three in code.

## Concepts

| Concept | Formula |
|---------|---------|
| Bayes' theorem | `P(H | E) = P(E | H) P(H) / P(E)` |
| Evidence | `P(E) = P(E | H) P(H) + P(E | not H) P(not H)` |
| Test terms | sensitivity `= P(+ | sick)`, specificity `= P(− | healthy)` |
| Discrete update | `posterior = prior * likelihood`, then divide by the sum |
| Sequential updates | today's posterior is tomorrow's prior |
| Beta prior for a rate | `Beta(α, β)`; after `s` successes and `f` failures it becomes `Beta(α + s, β + f)` |
| Beta mean | `α / (α + β)` |

## Reading from your library 📚

* **IMS**, Ch. 1 (Bayes' theorem) and Ch. 11 *Bayesian Statistics* (priors, posteriors, the beta binomial model).
* **EMAI**, Ch. 8 *Probabilistic Generative Models* (Bayes' rule at the heart of generative models).

## Your tasks (in `bayes.py`)

1. `posterior_positive(prior, sensitivity, specificity)`: `P(sick | +)`
2. `sequential_posterior(prior, sensitivity, specificity, results)`: list of `True` (+) / `False` (−)
3. `bayes_update(prior, likelihood)` for a discrete set of hypotheses
4. `beta_update(alpha, beta, successes, failures)` and 5. `beta_mean(alpha, beta)`
6. `prob_b_beats_a(a, b, n, seed)`: `P(rate_B > rate_A)` by sampling both Beta posteriors (`a` and `b` are `(alpha, beta)` tuples)

## How to check your work

```bash
cd "Day21 - Bayes Theorem"
python -m pytest -v
python bayes.py
```

<details>
<summary>💡 Hints</summary>

* A negative result uses `P(− | sick) = 1 − sensitivity` and `P(− | healthy) = specificity`.
* `prob_b_beats_a`: `rng.beta(*a, n)` and `rng.beta(*b, n)`, then the mean of the comparison. Draw A first, then B, from one `rng`.

</details>

## Stretch goals ⭐

1. Plot the posterior after 0, 1, 2 and 3 positive tests. How many positives make you more than 99% sure?
2. Plot the two Beta posteriors of the A/B test with your Day 20 skills (the Beta density is `x^(α−1)(1−x)^(β−1) / B(α, β)`).

## Self-check questions

* Why is `P(sick | +)` so much smaller than the sensitivity when the disease is rare?
* What does a `Beta(1, 1)` prior say about the conversion rate before any data?
