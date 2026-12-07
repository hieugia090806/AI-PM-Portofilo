# 🤖 Machine Learning Models with scikit-learn in 30 Days

A 30 day, project based course that follows [`04_Mathematics_for_Machine_Learning`](../04_Mathematics_for_Machine_Learning). You built many of these models from scratch in NumPy; now you learn to use the industry standard library well: pipelines, honest validation, tuning, interpretation and serving. Each day solves a realistic Vietnamese business problem: pricing apartments in Ho Chi Minh City, predicting customer churn, classifying product reviews, catching e wallet fraud and predicting late deliveries.

## How each day works

Every `DayXX` folder contains:

* **`README.md`**: concepts, a **Reading** section pointing to the exact chapters of the books in your library, your tasks, hints, stretch goals and self-check questions.
* **a starter `.py` file**: function skeletons with `TODO` comments. You write the code.
* **`test_dayXX.py`** + **`expected.json`**: grade yourself. Many tests check behaviour (overfitting appears, leakage inflates scores, calibration lowers the Brier score) rather than exact numbers, so they teach as well as grade.

```bash
pip install -r requirements.txt
cd "Day01 - The scikit-learn API"
python -m pytest -v          # all green ✅ = day done
python sk_api.py             # every file also runs on its own and prints a demo
```

Every test suite was checked against a reference solution on **scikit-learn 1.5 (pandas 2.2)** and **scikit-learn 1.9 (pandas 3.0)**. Stuck? Read the 💡 Hints first, then ask Claude for a hint rather than the answer.

## One time setup

```bash
python --version                 # Python 3.11 or newer
pip install -r requirements.txt  # numpy, pandas, scikit-learn, pytest, joblib (matplotlib optional)
```

Optional extras used only in stretch goals: `xgboost`, `lightgbm`, `shap`, `imbalanced-learn`, `fastapi`, `uvicorn`.

## Your library 📚

Each Day's **Reading** section points to books from your Google Drive folder:

| Short name | Book | Best for |
|------------|------|----------|
| **HOML** | *Hands On Machine Learning with Scikit Learn, Keras and TensorFlow*, Aurélien Géron (O'Reilly) | the main companion: every model, with scikit-learn code |
| **IMLP** | *Introduction to Machine Learning with Python*, Müller and Guido (O'Reilly) | clear explanations of models, pipelines, evaluation, text |
| **DMLS** | *Designing Machine Learning Systems*, Chip Huyen (O'Reilly) | data, leakage, evaluation, deployment and monitoring in real companies |
| **IML** | *Interpretable Machine Learning*, Christoph Molnar | permutation importance, partial dependence, SHAP |
| **MML** | *Mathematics for Machine Learning*, Deisenroth, Faisal, Ong | the maths behind regression, PCA, Gaussian mixtures, SVMs |
| **MLE** | *Machine Learning Engineering*, Andriy Burkov | the project lifecycle, evaluation, deployment, serving |
| **SMLP** | *Statistics and Machine Learning in Python*, Duchesnay, Löfstedt, Feki | extra worked examples |
| **PML** | *Probabilistic Machine Learning*, Kevin Murphy | deeper theory (calibration, probabilistic models) |
| **MLSys** | *Machine Learning Systems*, Vijay Janapa Reddi (Harvard) | ML operations and deployment |

Chapter numbers follow the common editions (HOML 2nd or 3rd edition); if yours differs, look the section title up in the table of contents.

## Roadmap

### Phase 1: Foundations (Days 01 to 05)

| Day | Topic | Project |
|-----|-------|---------|
| 01 | The scikit-learn API | Iris flowers, dummy baseline, KNN |
| 02 | Exploring Data for ML | HCMC apartment listings: missing values, outliers, stratified split |
| 03 | Preprocessing | imputers, scalers, encoders, ColumnTransformer, leakage |
| 04 | Pipelines | raw listing rows to a price |
| 05 | Custom Transformers | ratio features, quantile clipper, smoothed target encoder |

### Phase 2: Regression (Days 06 to 10)

| Day | Topic | Project |
|-----|-------|---------|
| 06 | Linear Regression | log prices, coefficients as % effects, vs your NumPy least squares |
| 07 | Regularisation | Ridge, Lasso, Elastic Net paths on the diabetes data |
| 08 | Nonlinear Features and Learning Curves | iced tea sales vs temperature |
| 09 | Neighbours and Trees for Regression | scaling for KNN, overfitting trees |
| 10 | Apartment Price Model | 🏁 milestone: model comparison, log target, joblib, model card |

### Phase 3: Classification (Days 11 to 19)

| Day | Topic | Project |
|-----|-------|---------|
| 11 | Logistic Regression | breast cancer: probabilities, thresholds, odds ratios |
| 12 | Classification Metrics | churn: precision, recall, ROC and PR AUC, cost based threshold |
| 13 | Text Classification | product review sentiment with bag of words |
| 14 | Support Vector Machines | moons, C and gamma, scaling |
| 15 | Decision Trees | churn trees, importances, cost complexity pruning |
| 16 | Random Forests | out of bag score, variance reduction |
| 17 | Gradient Boosting | staged predictions, early stopping, native categories |
| 18 | Imbalanced Data | e wallet fraud (1.3%): class weights, oversampling, precision at k |
| 19 | Customer Churn Classifier | 🏁 milestone: model comparison, out of fold threshold, campaign value, report |

### Phase 4: Unsupervised Learning (Days 20 to 23)

| Day | Topic | Project |
|-----|-------|---------|
| 20 | K Means Customer Segmentation | elbow, silhouette, personas, churn by segment |
| 21 | Density and Hierarchical Clustering | DBSCAN, agglomerative, Gaussian mixtures, BIC |
| 22 | Dimensionality Reduction | PCA on handwritten digits, PCA in a pipeline |
| 23 | Anomaly Detection | Isolation Forest and LOF on transactions without labels |

### Phase 5: Model Selection and Engineering (Days 24 to 30)

| Day | Topic | Project |
|-----|-------|---------|
| 24 | Cross Validation Strategies | group and time splits, the feature selection leakage trap |
| 25 | Hyperparameter Tuning | grid, random and nested search |
| 26 | Model Interpretation | permutation importance, partial dependence, local reasons |
| 27 | Feature Selection and Leakage | filter, wrapper, embedded; finding the leaking column |
| 28 | Saving and Serving Models | request validation, batch predictions, FastAPI app |
| 29 | Error Analysis and Calibration | errors by district, reliability, paired model comparison |
| 30 | Late Delivery Prediction | 🎓 capstone: time split, leakage check, model comparison, drivers, report |

## What comes next

After Day 30 you can take a tabular problem from raw data to a served model. The next folder is `06_Deep_Learning_with_PyTorch`, where `loss.backward()` is the autograd engine you wrote in maths Day 18.

## Folder notes

* `data/`: the five course datasets (see `data/README.md`).
* `mldata.py`: `load("houses_hcm")`, `houses_clean()` and `churn_xy()` helpers.
* `checker.py`: compares your results with each Day's `expected.json` (no need to edit).
* `pytest.ini`: lets every Day's tests import the helpers above.
