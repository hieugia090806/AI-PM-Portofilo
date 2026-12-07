# Day 25: Naive Bayes Milestone 🏁

> **Phase 3: Probability and Statistics (milestone)** · ⏱️ 60 to 90 minutes

## What you will learn

Time to combine Days 19 to 24 into a real classifier: a **spam filter** built only from probability. **Multinomial Naive Bayes** uses Bayes' theorem (Day 21), word counts as likelihoods (Day 20), maximum likelihood estimates with smoothing (Day 23), and log probabilities to avoid underflow. It is fast, needs little data, and was the algorithm behind the first successful email spam filters.

## Concepts

| Step | Formula |
|------|---------|
| Bayes | `P(class | message) ∝ P(class) · P(message | class)` |
| "Naive" assumption | words are independent given the class: `P(message | c) = Π P(wordᵢ | c)` |
| Prior | `P(c)` = fraction of training messages in class `c` |
| Laplace smoothing | `P(w | c) = (count(w, c) + α) / (total words in c + α · |V|)` (never 0 for unseen words) |
| Score in logs | `log P(c) + Σ countᵢ · log P(wᵢ | c)`, predict the class with the highest score |
| Unknown words | ignored at prediction time (they are not in the vocabulary) |

## Reading from your library 📚

* **ESL**, Sec. 6.6.3 *Naive Bayes Classifier*.
* **EMAI**, Ch. 8 *Probabilistic Generative Models* (Naive Bayes as the simplest generative classifier).
* **IMS**, Ch. 11 *Bayesian Statistics* (priors and smoothing as pseudo counts).

## Your tasks (in `naive_bayes.py`)

1. `tokenize(text)`
2. `NaiveBayes.fit(messages, labels)`: learn `classes_`, `vocab_` (sorted), `class_log_prior_` and `feature_log_prob_` (shape `(n_classes, |V|)`)
3. `NaiveBayes.count_matrix(messages)`: word count rows using the learned vocabulary
4. `NaiveBayes.predict_log_scores(messages)`
5. `NaiveBayes.predict(messages)` and 6. `NaiveBayes.score(messages, labels)` (accuracy)
7. `top_spam_words(model, k)`: the `k` words with the largest `log P(w | spam) − log P(w | ham)`

## How to check your work

```bash
cd "Day25 - Naive Bayes Milestone"
python -m pytest -v
python naive_bayes.py
```

<details>
<summary>💡 Hints</summary>

* Build the count matrix once in `fit`, then for each class sum the rows of that class: `counts[labels == c].sum(axis=0)`.
* `predict_log_scores` is one matrix product: `X @ feature_log_prob_.T + class_log_prior_`.
* Keep `classes_` sorted (`np.unique`) so the column order is predictable.

</details>

## Stretch goals ⭐

1. Try `alpha = 0.01` and `alpha = 10`. How does accuracy on the test messages change?
2. Turn the log scores into probabilities with the softmax trick (subtract the max before `exp`). This is the same trick you will use in Day 26.

## Self-check questions

* Why would one unseen word make the whole probability 0 without smoothing?
* "Naive" independence is obviously false for language ("free" and "prize" appear together). Why does the classifier still work well?
