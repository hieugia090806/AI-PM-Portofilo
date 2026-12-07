# Day 27: Feature Selection and Leakage 🧪

> **Phase 5: Model Selection and Engineering** · ⏱️ 60 minutes

## What you will learn

More features are not always better: useless columns add noise, slow training and make models harder to explain. Today you add 20 pure noise columns to the churn data and test three ways to remove them: a **filter** (mutual information), a **wrapper** (recursive feature elimination) and an **embedded** method (keep what a random forest finds important). Then you hunt for the worst kind of feature: one that **leaks the answer**. In the delivery dataset one column is only known after the delivery is finished. A single feature that predicts the label far better than everything else is the classic alarm bell.

## Concepts

| Method | Tool | Idea |
|--------|------|------|
| Filter | `SelectKBest(mutual_info_classif, k)` | score each feature alone, keep the best `k` |
| Wrapper | `RFE(estimator, n_features_to_select)` | repeatedly fit and drop the weakest feature |
| Embedded | `SelectFromModel(RandomForestClassifier(), threshold="1.5*mean")` | keep features the model itself uses |
| Leakage alarm | one feature alone reaches a suspiciously high ROC AUC (≥ 0.85 here, while honest features stay below 0.8) | too good to be true: probably information from the future or from the label itself |

## Reading from your library 📚

* **DMLS**, Ch. 5 *Feature Engineering*, sections *Data Leakage* and *Engineering Good Features* (feature importance, feature generalisation).
* **IMLP**, Ch. 4, section *Automatic Feature Selection* (univariate statistics, model based selection, iterative selection).
* **MLE** (Burkov), chapter *Feature Engineering*.

## Your tasks (in `feature_selection.py`)

1. `add_noise(X, n, seed)`: append `n` columns `noise_0`, `noise_1`, ... of random normal values
2. `kbest_names(X, y, k)`: names kept by mutual information (`random_state=0`)
3. `rfe_names(X, y, n)`: names kept by RFE with a scaled logistic regression
4. `forest_names(X, y, threshold)`: names kept by `SelectFromModel` with a random forest (compare `"median"` with `"1.5*mean"`)
5. `noise_kept(names)`: how many selected names are noise columns
6. `leakage_suspects(df, target, threshold)`: numeric columns whose single feature AUC (or `1 − AUC`) reaches the threshold

## How to check your work

```bash
cd "Day27 - Feature Selection and Leakage"
python -m pytest -v
python feature_selection.py
```

<details>
<summary>💡 Hints</summary>

* `selector.get_support()` is a boolean mask over the columns: `list(X.columns[mask])`.
* `RFE` needs the model's `coef_`; put the scaling in front with `X_scaled = StandardScaler().fit_transform(X)` (or use `importance_getter`).
* Single feature AUC: `roc_auc_score(y, df[col])`; use `max(auc, 1 − auc)` so negative relationships count too.

</details>

## Stretch goals ⭐

1. Compare 5 fold CV AUC with all features, with noise, and with each selected set.
2. Remove the leaking column from the deliveries data and check how far the "too good" score falls. You will need this on Day 30.

## Self-check questions

* Why must feature selection be inside the cross validation pipeline (remember Day 24)?
* Name two other ways leakage sneaks into real projects (think timestamps, IDs, duplicates).
