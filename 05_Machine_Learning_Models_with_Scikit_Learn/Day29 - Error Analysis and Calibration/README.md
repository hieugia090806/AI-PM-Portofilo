# Day 29: Error Analysis and Calibration 🔬

> **Phase 5: Model Selection and Engineering** · ⏱️ 60 minutes

## What you will learn

One average metric hides a lot. A price model with 12% average error may be 6% off in Thu Duc and 25% off in District 1, and that is where the expensive mistakes are. Today you **slice** the errors by segment, inspect the worst predictions, and check whether a classifier's probabilities mean what they say (**calibration**: of all customers given 30% churn risk, do about 30% churn?). Finally you compare two models **fold by fold** instead of trusting two averages.

## Concepts

| Tool | Question |
|------|----------|
| Error by segment | where does the model fail? (district, size, price range) |
| Worst predictions | are they data errors, rare cases or a missing feature? |
| `calibration_curve(y, p, n_bins)` | in each probability bin: average predicted vs actual rate |
| Brier score | `mean((p − y)²)`; lower is better; rewards calibrated **and** sharp probabilities |
| `CalibratedClassifierCV(model, method="isotonic", cv=5)` | learns a mapping from raw scores to calibrated probabilities |
| Paired comparison | same folds for both models; count how often A beats B and the mean difference |

Random forests are often badly calibrated: averaging many trees pulls probabilities away from 0 and 1.

## Reading from your library 📚

* **DMLS**, Ch. 6, section *Model Offline Evaluation* (perturbation tests, slice based evaluation, model calibration).
* **HOML**, Ch. 2, section *Analyze the Best Models and Their Errors*.
* **PML** (Probabilistic Machine Learning, Murphy), the section on calibration of probabilistic classifiers.

## Your tasks (in `error_analysis.py`)

1. `error_by_segment(df, segment)`: per group `count`, `mae`, `mape`, sorted by `mape` (worst first)
2. `worst_predictions(df, k)`: the `k` rows with the largest absolute percentage error
3. `calibration_table(y, p, n_bins)`: DataFrame `mean_predicted`, `fraction_positive`
4. `brier(y, p)`
5. `calibrated_forest(X_train, y_train)`: isotonic calibration around a random forest
6. `paired_comparison(model_a, model_b, X, y)`: dict `mean_diff`, `a_wins`, `n_folds` using 10 fold ROC AUC

## How to check your work

```bash
cd "Day29 - Error Analysis and Calibration"
python -m pytest -v
python error_analysis.py
```

<details>
<summary>💡 Hints</summary>

* The provided `price_predictions()` returns the test listings with `price_billion` and `pred` columns.
* Absolute percentage error: `(pred − price).abs() / price`.
* `calibration_curve` returns `(fraction_positive, mean_predicted)`: note the order.

</details>

## Stretch goals ⭐

1. Draw reliability diagrams for the raw and calibrated forests (`CalibrationDisplay.from_predictions`).
2. Slice the churn model's recall by `plan` and `city`. Is the model fair to every segment?

## Self-check questions

* Why can a model have a good ROC AUC but useless probabilities?
* Model A beats B by 0.004 AUC on average but wins only 6 of 10 folds. Would you switch to A?
