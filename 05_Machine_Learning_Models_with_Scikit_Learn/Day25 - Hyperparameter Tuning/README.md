# Day 25: Hyperparameter Tuning 🎛️

> **Phase 5: Model Selection and Engineering** · ⏱️ 60 minutes

## What you will learn

Every model has knobs. Instead of turning them by hand, let cross validation search for you. **Grid search** tries every combination; **random search** samples combinations from distributions and usually finds as good a result in far less time when only a few knobs matter. And because the best CV score of a search is itself optimistically biased (you picked the winner on those folds), **nested cross validation** gives an honest estimate of the whole tuning procedure.

## Concepts

| Tool | What it does |
|------|--------------|
| `GridSearchCV(model, param_grid, cv, scoring)` | tries every combination, refits the best on all data (`best_estimator_`) |
| `RandomizedSearchCV(model, param_distributions, n_iter, random_state)` | tries `n_iter` random combinations |
| `scipy.stats.loguniform(1e-3, 1)` | sample learning rates evenly on a log scale |
| `scipy.stats.randint(8, 64)` | sample integers |
| `search.cv_results_` | every combination with its mean and std score |
| Nested CV | `cross_val_score(GridSearchCV(...), X, y, cv=outer)`: tuning happens inside each outer fold |

## Reading from your library 📚

* **HOML**, Ch. 2, section *Fine Tune Your Model* (grid search, randomised search, ensemble methods, analysing the best models).
* **IMLP**, Ch. 5, section *Grid Search* (the danger of overfitting the parameters, nested cross validation).

## Your tasks (in `tuning.py`)

1. `grid_search_forest(X, y, grid)`: return the fitted `GridSearchCV`
2. `random_search_boosting(X, y, n_iter, seed)`: return the fitted `RandomizedSearchCV`
3. `results_table(search, k)`: the top `k` rows of `cv_results_` with `params`, `mean_test_score`, `std_test_score`
4. `nested_cv_auc(X, y, grid)`: mean outer score of a grid search inside `cross_val_score`

## How to check your work

```bash
cd "Day25 - Hyperparameter Tuning"
python -m pytest -v
python tuning.py
```

<details>
<summary>💡 Hints</summary>

* Use `scoring="roc_auc"` and `cv=StratifiedKFold(3, shuffle=True, random_state=0)` everywhere (3 folds keep today fast).
* `pd.DataFrame(search.cv_results_).sort_values("rank_test_score")`.

</details>

## Stretch goals ⭐

1. Plot the random search's sampled learning rates against their scores. Is there a clear sweet spot?
2. Try `HalvingRandomSearchCV` (`from sklearn.experimental import enable_halving_search_cv`). How much faster is it?

## Self-check questions

* Why is `best_score_` of a search an optimistic estimate of performance on new data?
* When would grid search beat random search?
