# Day 16: Random Forests 🌳🌳🌳

> **Phase 3: Classification** · ⏱️ 45 to 60 minutes

## What you will learn

One tree is unstable; hundreds of different trees voting together are not. A **random forest** trains each tree on a **bootstrap sample** of the rows (maths Day 24) and lets each split look at only a random subset of features, so the trees make different mistakes that cancel out. You get a strong model with almost no tuning, plus a free validation score from the rows each tree never saw (**out of bag**). Today you measure exactly how much a forest reduces variance compared with a single tree.

## Concepts

| Concept | Meaning |
|---------|---------|
| Bagging | train each model on a bootstrap sample, average the predictions |
| `max_features="sqrt"` | each split considers only √(n features): decorrelates the trees |
| `oob_score=True` | each tree is scored on the ~37% of rows it did not see; `oob_score_` ≈ test accuracy for free |
| `n_estimators` | more trees never overfit, they only cost time; the score plateaus |
| `ExtraTreesClassifier` | even more random (random thresholds), often similar accuracy, faster |
| Seed spread | train with different `random_state`s: the spread of test scores measures variance |

## Reading from your library 📚

* **HOML**, Ch. 7 *Ensemble Learning and Random Forests* (voting, bagging and pasting, out of bag evaluation, random forests, extra trees, feature importance).
* **IMLP**, Ch. 2, section *Ensembles of Decision Trees*.

## Your tasks (in `forests.py`)

1. `random_forest(n_estimators, max_features, seed)`: with `oob_score=True`
2. `oob_vs_test(X_train, X_test, y_train, y_test)`: `(oob_score_, test accuracy)` of a 300 tree forest
3. `trees_curve(X_train, X_test, y_train, y_test, ns)`: test ROC AUC for each number of trees
4. `seed_spread(make_model, X_train, X_test, y_train, y_test, seeds)`: std of test AUC over seeds
5. `extra_trees_auc(...)`: test AUC of `ExtraTreesClassifier(300, min_samples_leaf=3, random_state=0)`

## How to check your work

```bash
cd "Day16 - Random Forests"
python -m pytest -v
python forests.py
```

<details>
<summary>💡 Hints</summary>

* `make_model` is a function `seed → unfitted model`, for example `lambda s: DecisionTreeClassifier(max_depth=6, random_state=s)`.
* Pass `n_jobs=-1` to use all your CPU cores (the tests do not need it).

</details>

## Stretch goals ⭐

1. Compare the forest's impurity importances with the single tree's from Day 15.
2. Set `max_features=None` (every split sees every feature, i.e. plain bagging). Does the forest get worse?

## Self-check questions

* Why is the out of bag score almost free, and when could it mislead you?
* Why does adding trees never cause overfitting, while making each tree deeper can?
