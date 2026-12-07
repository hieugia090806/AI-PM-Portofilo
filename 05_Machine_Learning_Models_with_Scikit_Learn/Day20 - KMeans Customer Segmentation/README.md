# Day 20: K Means Customer Segmentation 🧩

> **Phase 4: Unsupervised Learning** · ⏱️ 60 minutes

## What you will learn

No labels today. Marketing asks: "what **kinds** of customers do we have?" **K means** groups customers so that each one is close to the centre of its group. You choose the features, scale them (K means uses distances, like KNN), pick the number of clusters with the **elbow** and **silhouette** methods, then turn the clusters into personas a marketer understands ("loyal big spenders", "drifting away") and check which segment churns most.

## Concepts

| Concept | Meaning |
|---------|---------|
| `KMeans(n_clusters=k, n_init=10, random_state=0)` | repeat: assign each point to the nearest centre, move centres to the mean |
| Inertia | sum of squared distances to the nearest centre; always falls as `k` grows |
| Elbow | the `k` after which inertia stops falling quickly |
| Silhouette | `(b − a) / max(a, b)` per point, `a` = mean distance in own cluster, `b` = to the nearest other cluster; from −1 to 1, higher is better |
| Cluster profile | the mean of each **original** (unscaled) feature per cluster |

## Reading from your library 📚

* **HOML**, Ch. 9 *Unsupervised Learning Techniques*, section *Clustering Algorithms: k means and DBSCAN* (k means, finding the optimal number of clusters, silhouette).
* **IMLP**, Ch. 3, section *k Means Clustering*.

## Your tasks (in `segmentation.py`)

1. `segment_matrix(df)`: the `SEGMENT_FEATURES` scaled with `StandardScaler`
2. `fit_kmeans(X, k)`
3. `inertia_curve(X, ks)` and 4. `silhouette_curve(X, ks)`
5. `cluster_profiles(df, labels)`: mean of each segment feature and the cluster `size`, per cluster
6. `churn_by_cluster(df, labels)`: churn rate per cluster, highest first

## How to check your work

```bash
cd "Day20 - KMeans Customer Segmentation"
python -m pytest -v
python segmentation.py
```

<details>
<summary>💡 Hints</summary>

* `silhouette_score(X, labels)` lives in `sklearn.metrics`; it needs at least 2 clusters.
* Profiles: `df[SEGMENT_FEATURES].groupby(labels).mean()`, then add `size` with `pd.Series(labels).value_counts()`.

</details>

## Stretch goals ⭐

1. Give each cluster a persona name and a marketing action in a small table.
2. Try `MiniBatchKMeans` and time it against `KMeans` on the data repeated 100 times.

## Self-check questions

* Why must segmentation features be scaled, and what would happen to clusters if spend stayed in thousands of VND?
* K means assumes round, similar sized clusters. What kind of data breaks it? (Tomorrow.)
