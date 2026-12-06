"""Day 30 capstone: an end-to-end churn prediction project with pandas and NumPy only.

Timeline (no data leakage!):
    history window : orders up to and including CUTOFF   -> features
    outcome window : orders after CUTOFF until TODAY     -> label (churned = no valid order in this window)

Fill in every TODO, then run:  python -m pytest -v   and   python churn_project.py
"""
from pathlib import Path

import numpy as np
import pandas as pd

CUTOFF = pd.Timestamp("2026-03-01")
TODAY = pd.Timestamp("2026-06-30")
FEATURES = ["recency_days", "frequency", "monetary", "avg_order_value", "distinct_categories",
            "tenure_days", "reviews", "region_Central", "region_North", "region_South"]


# ---------------------------------------------------------------- 1. labels
def split_by_time(orders, cutoff=CUTOFF):
    """Valid orders only (status != 'cancelled'), split into (history: order_date <= cutoff, future: after)."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def make_labels(history, future):
    """For every customer with at least one history order: churned = 1 if they have NO future order, else 0.
    A Series named 'churned' indexed by customer_id (sorted)."""
    # TODO
    raise NotImplementedError("TODO: implement this")


# ---------------------------------------------------------------- 2. features (history only!)
def make_features(customers, cities, history, order_items, payments, reviews, cutoff=CUTOFF):
    """One row per customer in history, indexed by customer_id (sorted), with exactly the FEATURES columns:
    recency_days    days from the last history order to cutoff
    frequency       number of history orders
    monetary        sum of payments of history orders (0 if none)
    avg_order_value monetary / frequency, rounded to 0
    distinct_categories  different product categories bought in history orders
    tenure_days     days from signup_date to cutoff
    reviews         reviews written on or before cutoff (0 if none)
    region_*        one-hot region (int)"""
    # TODO
    raise NotImplementedError("TODO: implement this")


def _products_categories():
    """Helper (given): product_id -> category_id."""
    from vinashop import load
    return load("products")[["product_id", "category_id"]]


def build_dataset(data, cutoff=CUTOFF):
    """Join features and labels (inner join on customer_id) and add split = 'test' if (customer_id * 37) % 10 >= 8
    else 'train'. data is a dict of DataFrames: customers, cities, orders, order_items, payments, reviews."""
    # TODO
    raise NotImplementedError("TODO: implement this")


# ---------------------------------------------------------------- 3. model (NumPy logistic regression)
def standardise(train, test):
    """z-score both frames using the TRAIN mean and std (ddof=0); columns with std 0 are only centred.
    Return (train_scaled, test_scaled) as float NumPy arrays."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def sigmoid(z):
    """1 / (1 + e^-z)."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def train_logistic_regression(X, y, lr=0.1, epochs=3000, l2=0.01):
    """Gradient descent from all-zero weights. Add a bias column of ones FIRST (weights[0] is the bias).
    Each epoch: p = sigmoid(Xb @ w); grad = Xb.T @ (p - y) / n + l2 * w (do not regularise the bias: grad[0]
    without the l2 term); w -= lr * grad. Return w."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def predict_proba(X, w):
    """Probabilities sigmoid(Xb @ w) with the bias column added."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def log_loss(y, p, eps=1e-12):
    """Mean binary cross-entropy -mean(y log p + (1 - y) log(1 - p)), with p clipped to [eps, 1 - eps]."""
    # TODO
    raise NotImplementedError("TODO: implement this")


# ---------------------------------------------------------------- 4. evaluation and report
def evaluate(y, proba, threshold=0.5):
    """{'accuracy', 'precision', 'recall', 'f1', 'auc'} rounded to 3. AUC = probability that a random churner
    gets a higher score than a random non-churner (ties count 0.5); 0.5 if a class is missing."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def run(data):
    """The whole project. Return a dict:
    {'customers': rows in the dataset, 'churn_rate': mean label rounded to 3,
     'train_size', 'test_size', 'baseline_accuracy': accuracy of always predicting the TRAIN majority class on the
     test set (rounded to 3), 'train': evaluate(...) on train, 'test': evaluate(...) on test,
     'weights': {feature: weight rounded to 3} (without the bias), 'final_loss': train log_loss rounded to 4}"""
    # TODO
    raise NotImplementedError("TODO: implement this")


def write_report(results, path):
    """Markdown report with '# VinaShop churn model', a '## Data' section (customers, churn_rate, sizes),
    a '## Results' table with rows train and test and columns accuracy, precision, recall, f1, auc,
    the baseline accuracy, and a '## Feature weights' list sorted by absolute weight (largest first)."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def load_data():
    """All tables needed by the project (given)."""
    from vinashop import load
    return {t: load(t) for t in ["customers", "cities", "orders", "order_items", "payments", "reviews"]}


if __name__ == "__main__":
    import sys
    from pathlib import Path as _Path
    sys.path.insert(0, str(_Path(__file__).resolve().parents[1]))   # find vinashop.py in the top folder
    res = run(load_data())
    out = Path(__file__).parent / "churn_report.md"
    write_report(res, out)
    print(out.read_text(encoding="utf-8"))
