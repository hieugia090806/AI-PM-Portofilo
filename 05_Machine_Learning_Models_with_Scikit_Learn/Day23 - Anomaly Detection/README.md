# Day 23: Anomaly Detection 🕵️

> **Phase 4: Unsupervised Learning** · ⏱️ 45 to 60 minutes

## What you will learn

On Day 18 you had fraud labels. Often you do not: new fraud patterns appear before anyone has labelled them. **Anomaly detection** scores how unusual each transaction is without using labels. Today you compare a simple **robust z score** rule with **Isolation Forest** (anomalies are easy to isolate with random splits) and **Local Outlier Factor** (anomalies sit in sparse neighbourhoods). Because our data secretly has labels, you can measure how much fraud each method finds in its top alerts.

## Concepts

| Method | Idea | Score |
|--------|------|-------|
| Robust z score | distance from the median in units of MAD (median absolute deviation) | `|x − median| / (1.4826 · MAD)` |
| `IsolationForest(random_state=0)` | random trees; outliers end up in short branches | `-score_samples(X)`: higher = more anomalous |
| `LocalOutlierFactor(n_neighbors=20)` | local density compared with the neighbours' density | `-negative_outlier_factor_` |
| `contamination` | the share of points you expect to be anomalies; sets the cut off for `predict` (`−1` = anomaly) |
| Evaluation with hidden labels | precision at k (Day 18) and average precision |

## Reading from your library 📚

* **HOML**, Ch. 9, section *Using Gaussian Mixtures for Anomaly Detection* and *Other Algorithms for Anomaly and Novelty Detection* (Isolation Forest, Local Outlier Factor).
* **DMLS**, Ch. 8 *Data Distribution Shifts and Monitoring* (why unexpected inputs matter in production).

## Your tasks (in `anomaly.py`)

1. `features(df)`: numeric matrix for unsupervised scoring (log amount, hour, distance, transactions in 24 h, new device, foreign IP)
2. `robust_z(s)`: robust z score of a Series
3. `isolation_scores(X)`, 4. `lof_scores(X)`: higher = more anomalous (scale before LOF)
5. `precision_at_k(y, scores, k)` and 6. `evaluate(y, scores, k)`: `(average precision, precision at k)`
7. `flag(X, contamination)`: boolean array from `IsolationForest(contamination=...).fit_predict(X) == −1`

## How to check your work

```bash
cd "Day23 - Anomaly Detection"
python -m pytest -v
python anomaly.py
```

<details>
<summary>💡 Hints</summary>

* MAD: `(s − s.median()).abs().median()`.
* LOF only scores the data it was fitted on (with the default `novelty=False`): use `fit` then `-lof.negative_outlier_factor_`.

</details>

## Stretch goals ⭐

1. Compare the unsupervised scores with the supervised model of Day 18. How much do labels help?
2. Combine the three scores (average of their ranks). Does the ensemble beat each one?

## Self-check questions

* Why can a rule on a single column (amount) never catch a fraud that is only strange in combination (night + new device + far away)?
* What is the danger of setting `contamination` to 10% when real fraud is 1%?
