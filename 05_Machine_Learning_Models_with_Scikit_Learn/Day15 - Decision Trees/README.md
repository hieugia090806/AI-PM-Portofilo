# Day 15: Decision Trees 🌲

> **Phase 3: Classification** · ⏱️ 45 to 60 minutes

## What you will learn

Decision trees are the building block of the most successful models for tabular data (random forests tomorrow, gradient boosting on Day 17). A single tree is also one of the few models a manager can read. Today you grow churn trees of different depths, watch the classic overfitting gap appear, rank features by importance, and **prune** a tree with cost complexity pruning chosen by cross validation.

## Concepts

| Concept | Meaning |
|---------|---------|
| Gini impurity | `1 − Σ pₖ²` of a node; a split is chosen to reduce it as much as possible |
| `max_depth`, `min_samples_leaf` | stop growing early (pre pruning) |
| `ccp_alpha` | grow fully, then cut branches whose gain is not worth their size (post pruning) |
| `cost_complexity_pruning_path(X, y)` | the list of `ccp_alpha` values where the tree changes |
| `feature_importances_` | total impurity reduction per feature (normalised to sum to 1) |
| AUC on train vs test | the gap tells you how much the tree memorised |

## Reading from your library 📚

* **HOML**, Ch. 6 *Decision Trees* (training and visualising, the CART algorithm, Gini vs entropy, regularisation hyperparameters, instability).
* **IMLP**, Ch. 2, section *Decision trees* (controlling complexity, feature importance).
* **IML** (Interpretable Machine Learning, Molnar), chapter *Decision Tree* (why a short tree is an interpretable model).

## Your tasks (in `trees.py`)

1. `fit_tree(X, y, max_depth, min_samples_leaf, ccp_alpha)` with `random_state=0`
2. `depth_auc(X_train, X_test, y_train, y_test, depths)`: `(train_aucs, test_aucs)`
3. `top_importances(tree, k)`: Series of the `k` most important features
4. `pruning_alphas(X, y, every)`: every `every`th `ccp_alpha` from the pruning path (skip the last one, which leaves only the root)
5. `best_ccp_alpha(X, y, alphas)`: the alpha with the best 5 fold ROC AUC

## How to check your work

```bash
cd "Day15 - Decision Trees"
python -m pytest -v
python trees.py
```

<details>
<summary>💡 Hints</summary>

* `roc_auc_score(y, tree.predict_proba(X)[:, 1])`.
* `path = DecisionTreeClassifier(random_state=0).cost_complexity_pruning_path(X, y)`; the alphas are in `path.ccp_alphas`.
* `cross_val_score(..., scoring="roc_auc")`.

</details>

## Stretch goals ⭐

1. Plot train and test AUC against `ccp_alpha` (like the pruning example in the scikit-learn gallery).
2. Retrain the depth 4 tree on a different random half of the data. Do the top splits change? That instability is why forests exist.

## Self-check questions

* Which three features drive churn according to the tree, and do they make business sense?
* Why do impurity based importances favour features with many distinct values?
