# Day 03: Preprocessing 🧹

> **Phase 1: Foundations** · ⏱️ 45 to 60 minutes

## What you will learn

Models need numbers, without holes, on comparable scales. scikit-learn **transformers** fix that: imputers fill missing values, scalers standardise, encoders turn categories into numbers. They follow one golden rule: **`fit` on the training set only**, then `transform` both training and test sets with what was learned. Breaking that rule leaks test information into training. Today you build each transformer by hand and then combine them with a `ColumnTransformer`.

## Concepts

| Transformer | What `fit` learns | What `transform` does |
|-------------|-------------------|-----------------------|
| `SimpleImputer(strategy="median")` | the median of each column | fills `NaN` with it |
| `StandardScaler()` | mean and std of each column | `(x − mean) / std` |
| `OneHotEncoder(handle_unknown="ignore")` | the categories seen | one 0/1 column per category; unseen → all zeros |
| `OrdinalEncoder(categories=[[...]])` | the given order | `none → 0, basic → 1, full → 2` |
| `ColumnTransformer` | runs a different transformer on each group of columns | glues the results side by side |

Use **one hot** for categories without order (district) and **ordinal** for categories with an order (furnished).

## Reading from your library 📚

* **HOML**, Ch. 2, sections *Prepare the Data for Machine Learning Algorithms* (cleaning, handling text and categorical attributes, feature scaling).
* **IMLP**, Ch. 3 *Unsupervised Learning and Preprocessing* (scaling) and Ch. 4 *Representing Data and Engineering Features* (one hot encoding).

## Your tasks (in `preprocessing.py`)

1. `impute_and_scale(train, test)`: median imputer and standard scaler fitted on `train`, return both transformed arrays
2. `one_hot(train, test)`: return `(train_array, test_array, feature_names)`
3. `ordinal_furnished(s)`: encode `none < basic < full`
4. `build_preprocessor(numeric, categorical)`: the `ColumnTransformer`
5. `fit_transform_split(pre, train, test)`: fit on train, return transformed train and test
6. `leaky_vs_clean_means(train, test, col)`: the mean of the scaled **test** column when the scaler is fitted on train (clean) and on train + test (leaky)

## How to check your work

```bash
cd "Day03 - Preprocessing"
python -m pytest -v
python preprocessing.py
```

<details>
<summary>💡 Hints</summary>

* Numeric pipeline inside the ColumnTransformer: `make_pipeline(SimpleImputer(strategy="median"), StandardScaler())`; categorical: `make_pipeline(SimpleImputer(strategy="most_frequent"), OneHotEncoder(handle_unknown="ignore"))`.
* Ask the encoder for dense output with `OneHotEncoder(..., sparse_output=False)` so you get a normal NumPy array.

</details>

## Stretch goals ⭐

1. Try `MinMaxScaler` and `RobustScaler` on `area_m2`. Which one is least affected by the biggest apartments?
2. Add `SimpleImputer(add_indicator=True)`: what new column appears, and when is "was missing" itself useful information?

## Self-check questions

* Why would the scaled test mean be exactly 0 if you (wrongly) fitted the scaler on the test set?
* What happens to a district that appears only in the test set with `handle_unknown="ignore"`?
