# Day 10: Apartment Price Model Milestone 🏁

> **Phase 2: Regression (milestone)** · ⏱️ 90 minutes

## What you will learn

Put Days 01 to 09 together into the workflow every ML project follows: one pipeline from raw rows to prediction, a **log target** handled automatically, several candidate models compared fairly with cross validation **on the training set only**, one final evaluation on the untouched test set, the model saved to disk, and a small **model card** that records what you built and how good it is.

## Concepts

| Step | Tool |
|------|------|
| Raw rows in, price out | `Pipeline(prep, model)` |
| Train on log price, predict in billions | `TransformedTargetRegressor(regressor=pipe, func=np.log, inverse_func=np.exp)` |
| Fair comparison | `cross_val_score` on the **training** set, same folds for every model |
| One honest number | evaluate the chosen model **once** on the test set |
| Save / load | `joblib.dump(model, path)`, `joblib.load(path)` |
| Model card | a JSON file: model name, features, CV and test metrics, training rows, library versions |

## Reading from your library 📚

* **HOML**, Ch. 2, sections *Select and Train a Model*, *Fine Tune Your Model* and *Launch, Monitor, and Maintain Your System*.
* **DMLS**, Ch. 6 *Model Development and Offline Evaluation* (baselines, comparing models, the test set).
* **MLE** (Machine Learning Engineering, Burkov), chapter *Model Evaluation*.

## Your tasks (in `price_model.py`)

1. `build_model(regressor)`: preprocessor + regressor, wrapped in a log target `TransformedTargetRegressor`
2. `compare_models(train, candidates, cv)`: DataFrame indexed by model name with `rmse_mean`, `rmse_std`, sorted by `rmse_mean`
3. `final_evaluation(model, train, test)`: fit on train, return dict `rmse`, `mae`, `r2`, `mape` on test (in billions)
4. `save_model(model, path)` and `load_model(path)`
5. `write_model_card(path, name, cv_table, test_metrics, n_train)`: JSON file, returns the dict

## How to check your work

```bash
cd "Day10 - Apartment Price Model Milestone"
python -m pytest -v
python price_model.py        # compares models, saves price_model.joblib and price_model_card.json
```

<details>
<summary>💡 Hints</summary>

* Fix the folds once: `KFold(5, shuffle=True, random_state=0)`; pass the same object for every model.
* `mape`: `sklearn.metrics.mean_absolute_percentage_error` (it returns a fraction, 0.12 = 12%).
* `sklearn.__version__` gives the version for the model card.

</details>

## Stretch goals ⭐

1. Add `HistGradientBoostingRegressor` as a candidate. Does it beat Ridge? (You will meet boosting properly on Day 17.)
2. Load the saved model in a fresh Python session and price your dream apartment.

## Self-check questions

* Why compare models with cross validation on the training set instead of on the test set?
* Your model card says test MAPE is 12%. How would you explain that to a real estate agent?
