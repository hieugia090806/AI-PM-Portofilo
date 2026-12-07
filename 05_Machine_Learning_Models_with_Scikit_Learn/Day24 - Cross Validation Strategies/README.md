# Day 24: Cross Validation Strategies 🔀

> **Phase 5: Model Selection and Engineering** · ⏱️ 60 minutes

## What you will learn

Cross validation only tells the truth if the folds look like the real future. Random `KFold` is wrong when rows are grouped (several listings from the same building, several visits from the same patient) or ordered in time (tomorrow's orders are never in the training set). Today you meet the four splitters you will use for the rest of your career, see a model that looks good on random folds collapse on **unseen districts**, and reproduce the most famous leakage bug in ML: selecting features **before** cross validation on pure noise and "discovering" 90% accuracy.

## Concepts

| Splitter | Use when |
|----------|----------|
| `KFold(5, shuffle=True)` | rows are independent |
| `StratifiedKFold` | classification; keeps the class ratio in every fold |
| `GroupKFold` | rows come in groups that must never be split between train and validation |
| `TimeSeriesSplit` | data is ordered in time; always train on the past, validate on the future |
| Leakage through selection | any step that looks at `y` (feature selection, target encoding, tuning) must run **inside** each fold, i.e. inside the pipeline |

## Reading from your library 📚

* **IMLP**, Ch. 5, section *Cross Validation* (stratified k fold, leave one out, shuffle split, cross validation with groups).
* **DMLS**, Ch. 5, section *Data Leakage* (common causes, splitting time correlated data randomly, detecting leakage).
* **ESL** (maths course), Sec. 7.10.2 *The Wrong and Right Way to Do Cross validation*: today's noise experiment is exactly that example.

## Your tasks (in `cv_strategies.py`)

1. `fold_positive_rates(y, splitter)`: the share of positives in each validation fold
2. `random_vs_group(df)`: `(R² with KFold, R² with GroupKFold over districts)` for the provided pipeline
3. `time_folds(n, n_splits)`: list of `(last training index, first validation index)` from `TimeSeriesSplit`
4. `leaky_selection_accuracy(X, y)`: `SelectKBest` on **all** rows, then cross validate a classifier
5. `honest_selection_accuracy(X, y)`: the same steps inside a pipeline

## How to check your work

```bash
cd "Day24 - Cross Validation Strategies"
python -m pytest -v
python cv_strategies.py
```

<details>
<summary>💡 Hints</summary>

* `for _, val in splitter.split(X, y): rates.append(y[val].mean())` (pass `groups=` for `GroupKFold`).
* `cross_val_score(pipe, X, y, groups=df["district"], cv=GroupKFold(5))`.
* Leaky version: `X_sel = SelectKBest(f_classif, k=20).fit_transform(X, y)`, then `cross_val_score(LogisticRegression(), X_sel, y, cv=...)`.

</details>

## Stretch goals ⭐

1. Use `TimeSeriesSplit` on the deliveries data (sorted by time) and compare with shuffled `KFold`. Which estimate do you trust for next month?
2. Repeat the noise experiment 20 times with different seeds and plot both accuracies.

## Self-check questions

* Why does the model do worse on unseen districts, and which number should you report if the app will launch in a new district?
* In the noise experiment the "true" accuracy is 50%. Where exactly did the leak happen?
