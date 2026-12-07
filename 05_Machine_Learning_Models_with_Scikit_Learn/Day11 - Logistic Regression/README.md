# Day 11: Logistic Regression 🩺

> **Phase 3: Classification** · ⏱️ 45 to 60 minutes

## What you will learn

Classification starts with **logistic regression**, which you already built from scratch (maths Day 28, with your own Adam). scikit-learn's version adds what production needs: L2 regularisation through `C`, fast solvers and calibrated probabilities. Today you predict whether a breast tumour is malignant from 30 measurements (scikit-learn's built in *Breast Cancer Wisconsin* data), read the coefficients as **odds ratios**, and move the decision **threshold**, because in medicine a missed cancer costs far more than a false alarm.

## Concepts

| Concept | Code / meaning |
|---------|----------------|
| Model | `p = σ(w · x + b)`; trained by minimising cross entropy (maths Day 23) |
| `C` | inverse regularisation strength: **small C = strong penalty** (the opposite of Ridge's alpha) |
| Probabilities | `model.predict_proba(X)[:, 1]` |
| Default decision | `predict` uses threshold 0.5; you can choose your own |
| Odds ratio | `exp(w)`: how the odds multiply when that (standardised) feature rises by one std |
| Always scale | coefficients are only comparable, and the solver only converges well, on standardised features |

## Reading from your library 📚

* **HOML**, Ch. 4, section *Logistic Regression* (estimating probabilities, decision boundaries, softmax regression).
* **IMLP**, Ch. 2, section *Linear models for classification* (`C` and the effect of regularisation).
* **SMLP** (Statistics and Machine Learning in Python, Duchesnay, Löfstedt, Feki), the chapter on linear models for classification.

## Your tasks (in `logistic.py`)

1. `load_cancer()`: `(X, y)` with `y = 1` for **malignant**
2. `logistic_pipeline(C)`: scaler + `LogisticRegression(C=C, max_iter=5000)`
3. `predict_with_threshold(proba, threshold)`
4. `top_coefficients(pipe, k)`: the `k` largest weights by absolute value (signed), indexed by feature name
5. `c_sweep(X_train, X_test, y_train, y_test, Cs)`: dict `C → test accuracy`
6. `odds_ratios(pipe)`: Series of `exp(coef)`

## How to check your work

```bash
cd "Day11 - Logistic Regression"
python -m pytest -v
python logistic.py
```

<details>
<summary>💡 Hints</summary>

* In the raw dataset `target = 0` means malignant. Flip it: `y = 1 − target`.
* The fitted model is `pipe[-1]`; `pipe[-1].coef_[0]` holds one weight per feature; `pipe.feature_names_in_` holds the names.

</details>

## Stretch goals ⭐

1. Compare with your maths Day 28 logistic regression trained with Adam on the same scaled data. Are the weights close for a large `C`?
2. Plot test accuracy against `C` on a log axis from `1e-4` to `1e4`.

## Self-check questions

* Lowering the threshold from 0.5 to 0.2: what happens to missed cancers and to false alarms?
* Why can a feature with a big coefficient still be harmless to drop if another feature is almost a copy of it?
