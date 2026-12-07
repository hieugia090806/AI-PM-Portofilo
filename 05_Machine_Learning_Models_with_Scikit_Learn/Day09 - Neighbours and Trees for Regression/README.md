# Day 09: Neighbours and Trees for Regression 🌳

> **Phase 2: Regression** · ⏱️ 45 to 60 minutes

## What you will learn

Not every model is a weighted sum. **k nearest neighbours** predicts the average price of the `k` most similar listings; a **decision tree** asks yes/no questions ("area > 85 m²?", "District 1?") and predicts the average of the leaf it lands in. They capture nonlinear effects for free, but each has a weakness: KNN is ruined by unscaled features, and a deep tree memorises the training set. Today you measure both effects and print a tree's rules in plain text.

## Concepts

| Model | Key hyperparameter | Watch out for |
|-------|--------------------|---------------|
| `KNeighborsRegressor(n_neighbors=k)` | `k`: small = wiggly, large = smooth | distances are dominated by the feature with the largest numbers → **scale first** |
| `DecisionTreeRegressor(max_depth=d)` | depth, `min_samples_leaf` | an unlimited tree reaches train R² ≈ 1 and overfits |
| `export_text(tree, feature_names=...)` | | readable if/else rules |
| Trees and scaling | splits compare one feature with a threshold | scaling changes nothing |

## Reading from your library 📚

* **IMLP**, Ch. 2, sections *k Nearest Neighbors* and *Decision trees* (regression trees, controlling complexity).
* **HOML**, Ch. 6 *Decision Trees* (CART, regularisation hyperparameters, regression trees).

## Your tasks (in `neighbors_trees.py`)

1. `knn_model(k, scale)`: KNN, with a `StandardScaler` first when `scale=True`
2. `scaling_effect(train, test)`: test R² of KNN `(without scaling, with scaling)`
3. `tree_model(max_depth, min_samples_leaf)` with `random_state=0`
4. `depth_scores(train, test, depths)`: `(train_r2_list, test_r2_list)`
5. `tree_rules(tree, feature_names)`: the `export_text` string

## How to check your work

```bash
cd "Day09 - Neighbours and Trees for Regression"
python -m pytest -v
python neighbors_trees.py
```

<details>
<summary>💡 Hints</summary>

* Use only the numeric `FEATURES` today (missing values are filled by the provided `xy` helper).
* `export_text(tree, feature_names=list(feature_names))`.

</details>

## Stretch goals ⭐

1. Draw the tree of depth 3 with `sklearn.tree.plot_tree`.
2. Compare `min_samples_leaf=1` and `min_samples_leaf=20` for an unlimited depth tree.

## Self-check questions

* Which feature does the tree split on first, and does that match the Day 02 correlations?
* Why can a tree never predict a price higher than the most expensive listing in its training data?
