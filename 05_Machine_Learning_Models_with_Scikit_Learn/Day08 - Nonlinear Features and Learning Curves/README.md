# Day 08: Nonlinear Features and Learning Curves 📈

> **Phase 2: Regression** · ⏱️ 45 to 60 minutes

## What you will learn

A linear model can fit curves if you give it curved features: `x², x³` (**polynomial features**) or smooth piecewise curves (**splines**). The danger is overfitting, and scikit-learn has two diagnostic tools that show it: a **validation curve** (score against model complexity) and a **learning curve** (score against training set size). The data: daily iced tea sales of a shop in Thu Duc against the day's temperature, a clearly curved relationship (too hot and people stay indoors).

## Concepts

| Tool | What it shows |
|------|---------------|
| `PolynomialFeatures(degree, include_bias=False)` | adds `x², x³, ...` (and interactions with several inputs) |
| `SplineTransformer(n_knots, degree=3)` | smooth local curves, more stable than high degree polynomials |
| `validation_curve(model, X, y, param_name=..., param_range=...)` | train and validation scores for each complexity value |
| `learning_curve(model, X, y, train_sizes=...)` | train and validation scores as data grows |
| Underfitting | both curves low and close together → more complexity |
| Overfitting | train high, validation much lower → more data or less complexity |

## Reading from your library 📚

* **HOML**, Ch. 4, sections *Polynomial Regression* and *Learning Curves*.
* **IMLP**, Ch. 4, section *Interactions and Polynomials*.

## Your tasks (in `nonlinear_reg.py`)

1. `poly_model(degree)`: `PolynomialFeatures → StandardScaler → LinearRegression`
2. `spline_model(n_knots)`: `SplineTransformer → LinearRegression`
3. `degree_curve(X, y, degrees)`: `(train_scores, val_scores)` mean R² per degree with `validation_curve` (5 fold)
4. `best_degree(X, y, degrees)`: the degree with the highest validation R²
5. `learning_curve_scores(model, X, y, sizes)`: `(train_sizes_abs, train_mean, val_mean)`

## How to check your work

```bash
cd "Day08 - Nonlinear Features and Learning Curves"
python -m pytest -v
python nonlinear_reg.py
```

<details>
<summary>💡 Hints</summary>

* In `validation_curve`, the parameter of a pipeline step is named `"<step>__<param>"`. With `make_pipeline` the step names are the lowercase class names: `"polynomialfeatures__degree"`.
* Pass `cv=KFold(5, shuffle=True, random_state=0)` so the folds are not just "coolest days" and "hottest days".

</details>

## Stretch goals ⭐

1. Plot the fitted curves of degrees 1, 3 and 15 over the scatter of the data.
2. Plot the learning curves of degree 1 and degree 15 models. Which would benefit from more data?

## Self-check questions

* Why does the training score keep increasing with the degree while the validation score does not?
* Why are splines safer than a degree 15 polynomial near the edges of the data?
