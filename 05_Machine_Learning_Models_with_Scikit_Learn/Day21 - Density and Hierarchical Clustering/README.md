# Day 21: Density and Hierarchical Clustering 🌀

> **Phase 4: Unsupervised Learning** · ⏱️ 45 to 60 minutes

## What you will learn

K means fails on clusters that are not round blobs. **DBSCAN** groups points that are densely packed and labels isolated points as **noise** (`−1`); it finds the number of clusters itself and handles any shape. **Agglomerative (hierarchical) clustering** merges the closest groups step by step. **Gaussian mixtures** give soft, probabilistic memberships and let you pick `k` with the **BIC**. Today you compare all of them on shapes where you know the true answer, scored with the **adjusted Rand index**.

## Concepts

| Algorithm | Key settings | Strength |
|-----------|--------------|----------|
| `DBSCAN(eps, min_samples)` | neighbourhood radius and density | any shape, marks noise, no `k` needed |
| `AgglomerativeClustering(n_clusters, linkage)` | `"ward"`, `"single"`, `"average"`, `"complete"` | a full hierarchy (dendrogram); `single` follows chains |
| `GaussianMixture(n_components)` | covariance type | soft probabilities (`predict_proba`), BIC to choose `k` |
| Adjusted Rand index | `adjusted_rand_score(true, pred)` | 1 = identical grouping, ≈ 0 = random, label names do not matter |

## Reading from your library 📚

* **HOML**, Ch. 9, sections *DBSCAN*, *Other Clustering Algorithms* and *Gaussian Mixtures* (selecting the number of clusters with BIC).
* **IMLP**, Ch. 3, sections *Agglomerative Clustering* and *DBSCAN*.
* **MML**, Ch. 11 *Density Estimation with Gaussian Mixture Models*.

## Your tasks (in `clustering_more.py`)

1. `count_clusters(labels)`: `(number of clusters, number of noise points)`
2. `dbscan_labels(X, eps, min_samples)` (scaled first)
3. `agglomerative_labels(X, k, linkage)` (scaled first)
4. `compare_on_moons(X, y)`: dict algorithm → adjusted Rand index for k means, DBSCAN, single linkage, ward
5. `gmm_bic(X, ks)`: list of BIC values; 6. `best_k_by_bic(X, ks)`
7. `soft_membership(X, k)`: `predict_proba` of a fitted Gaussian mixture

## How to check your work

```bash
cd "Day21 - Density and Hierarchical Clustering"
python -m pytest -v
python clustering_more.py
```

<details>
<summary>💡 Hints</summary>

* `count_clusters`: clusters are the distinct labels except `−1`.
* Use `random_state=0` for `KMeans(n_init=10)` and `GaussianMixture`.

</details>

## Stretch goals ⭐

1. Draw a dendrogram with `scipy.cluster.hierarchy.dendrogram` for 50 customers from Day 20.
2. Use `NearestNeighbors` to plot the distance to each point's 5th neighbour, sorted. The "knee" is a good `eps`.

## Self-check questions

* Why does K means cut each moon in half, while DBSCAN and single linkage follow their shape?
* When is it useful that DBSCAN refuses to assign some points to any cluster?
