"""Day 26: Feature engineering for a churn model. A "valid order" has status != 'cancelled'. Today = 2026-06-30.

Fill in every TODO, then run: python -m pytest -v
"""
import pandas as pd

TODAY = pd.Timestamp("2026-06-30")


def rfm_table(orders, payments, today=TODAY):
    """One row per customer who has a valid order, indexed by customer_id (sorted):
    recency_days (days since last valid order), frequency (valid orders), monetary (sum of payments, 0 if none)."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def rfm_scores(rfm):
    """Add r_score, f_score, m_score from 1 to 5 using pd.qcut on ranks (rank(method='first')).
    Recent customers get high r_score (rank recency descending); frequent/high spenders get high f/m scores."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def one_hot_region(customers, cities):
    """customer_id plus one 0/1 column per region named region_<Region> (pd.get_dummies with prefix, dtype=int).
    Sorted by customer_id, fresh index."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def standardise(df, columns):
    """A copy where the given columns are z-scored with the POPULATION std (ddof=0), rounded to 4."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def hash_split(ids, test_mod=(8, 9)):
    """Deterministic split label per id: 'test' if (id * 37) % 10 is in test_mod, else 'train'.
    Return a Series indexed like ids (same as SQL Day 29)."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def build_feature_table(customers, cities, orders, payments, churn):
    """Model-ready table, one row per customer with a valid order, sorted by customer_id, fresh index:
    customer_id, recency_days, frequency, monetary, tenure_days (today - signup_date), region_* dummies,
    churned (= churn_predictions.actual_churn) and split (hash_split of customer_id)."""
    # TODO
    raise NotImplementedError("TODO: implement this")


if __name__ == "__main__":
    import sys
    from pathlib import Path as _Path
    sys.path.insert(0, str(_Path(__file__).resolve().parents[1]))   # find vinashop.py in the top folder
    from vinashop import load
    t = build_feature_table(load("customers"), load("cities"), load("orders"), load("payments"),
                            load("churn_predictions"))
    print(t.head(), t["split"].value_counts(), sep="\n\n")
