# Day 01: The scikit-learn API 🌸

> **Phase 1: Foundations** · ⏱️ 45 to 60 minutes

## What you will learn

Every model in scikit-learn, from a decision tree to gradient boosting, speaks the same small language: `fit`, `predict`, `score`. Learn it once and you can swap models in one line. Today you train your first real model on the famous **Iris** flowers, always compare it with a **dummy baseline**, and see why a model must be judged on data it has never seen.

## Concepts

| Concept | Code |
|---------|------|
| Estimator | any object with `fit(X, y)`: `KNeighborsClassifier(n_neighbors=5)` |
| Hyperparameters | set in the constructor, before seeing data |
| Learned parameters | attributes ending with `_` after fitting (`classes_`, `n_features_in_`) |
| Predict | `model.predict(X_new)` |
| Score | `model.score(X, y)` (accuracy for classifiers, R² for regressors) |
| Hold out data | `train_test_split(X, y, test_size=0.25, stratify=y, random_state=42)` |
| Baseline | `DummyClassifier(strategy="most_frequent")`: any real model must beat this |

```
X  = features (2D, one row per example)        y = target (1D, one value per example)
```

You built k nearest neighbours yourself on Day 02 of the maths course. Today it is one line.

## Reading from your library 📚

* **HOML** (Hands On Machine Learning, Géron), Ch. 1 *The Machine Learning Landscape* (types of ML, the main challenges, testing and validating).
* **IMLP** (Introduction to Machine Learning with Python, Müller and Guido), Ch. 1 *Introduction* (the "first application": classifying Iris species).

## Your tasks (in `sk_api.py`)

1. `load_iris_frame()`: features plus a `species` column holding the flower names
2. `split(df, test_size, seed)`: stratified split into `X_train, X_test, y_train, y_test`
3. `baseline_accuracy(...)`: test accuracy of the most frequent class
4. `fit_knn(X_train, y_train, k)`
5. `accuracy_by_k(X_train, X_test, y_train, y_test, ks)`: dict `k → test accuracy`
6. `predict_flower(model, measurements)`: species name for one flower given as a dict

## How to check your work

```bash
cd "Day01 - The scikit-learn API"
python -m pytest -v
python sk_api.py
```

<details>
<summary>💡 Hints</summary>

* `load_iris(as_frame=True)` returns a bunch with `.frame`, `.target` and `.target_names`.
* `predict_flower`: wrap the dict in a one row DataFrame (`pd.DataFrame([measurements])`) so the column names match training.

</details>

## Stretch goals ⭐

1. Plot test accuracy against `k` from 1 to 40. Where does it start to fall, and why?
2. Swap KNN for `DecisionTreeClassifier` without changing any other line. That is the power of the shared API.

## Self-check questions

* Why must `stratify=y` be used when classes are small or imbalanced?
* What would 100% training accuracy with `k = 1` tell you, and why is it not good news?
