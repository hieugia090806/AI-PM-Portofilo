# Day 14: Support Vector Machines 🌙

> **Phase 3: Classification** · ⏱️ 45 to 60 minutes

## What you will learn

A **support vector machine** looks for the boundary with the **widest margin** between classes; only the points closest to it (the support vectors) matter. With the **kernel trick** it draws curved boundaries without ever computing curved features explicitly. Today you separate two interlocking half moons that no straight line can split, tune the two key knobs `C` and `gamma` on a grid, and prove that SVMs are hopeless without feature scaling.

## Concepts

| Concept | Meaning |
|---------|---------|
| `LinearSVC(C)` | straight boundary, maximum margin |
| `SVC(kernel="rbf", C, gamma)` | curved boundary with the Gaussian (RBF) kernel |
| `C` | penalty for points inside the margin: large `C` = fewer training errors, risk of overfitting |
| `gamma` | how far one point's influence reaches: large `gamma` = very wiggly boundary |
| Support vectors | `model.n_support_` per class; fewer usually means a simpler model |
| Scaling | the RBF kernel uses distances (like KNN), so unscaled features break it |

## Reading from your library 📚

* **HOML**, Ch. 5 *Support Vector Machines* (large margin classification, soft margins, the kernel trick, the Gaussian RBF kernel).
* **MML**, Ch. 12 *Classification with Support Vector Machines* (the maths behind the margin and the dual).
* **IMLP**, Ch. 2, section *Kernelized Support Vector Machines*.

## Your tasks (in `svm.py`)

1. `moons(n, noise, seed)`: `make_moons` data
2. `linear_svm(C)` and 3. `rbf_svm(C, gamma)`: each with a `StandardScaler` first
4. `grid_accuracy(X, y, Cs, gammas)`: 2D array (rows = `C`, columns = `gamma`) of 5 fold accuracy
5. `n_support_vectors(pipe)`: total support vectors of a fitted RBF pipeline
6. `scaling_effect(X_train, X_test, y_train, y_test)`: test accuracy of an RBF SVM `(raw, scaled)`

## How to check your work

```bash
cd "Day14 - Support Vector Machines"
python -m pytest -v
python svm.py
```

<details>
<summary>💡 Hints</summary>

* `cross_val_score(rbf_svm(C, g), X, y, cv=5).mean()` inside two loops fills the grid.
* Use the breast cancer data from Day 11 for `scaling_effect`: its features range from 0.001 to 4 000.

</details>

## Stretch goals ⭐

1. Plot the decision boundary for `gamma = 0.1, 1, 50` (`DecisionBoundaryDisplay.from_estimator`).
2. Time `SVC` on 2 000 and on 20 000 points. Why do SVMs struggle with large datasets?

## Self-check questions

* Why can moving a point that is far from the boundary not change an SVM at all?
* Which corner of your `C`/`gamma` grid overfits, and how can you tell from the numbers?
