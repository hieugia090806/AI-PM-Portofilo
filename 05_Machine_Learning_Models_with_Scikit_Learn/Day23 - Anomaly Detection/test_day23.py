"""Tests for Day 23. Run: python -m pytest -v"""
import numpy as np
import pandas as pd
import pytest

import anomaly as m
from checker import Expected
from mldata import load

E = Expected(__file__)
DF = load("transactions")
Y = DF["is_fraud"]


@pytest.fixture(scope="module")
def X():
    return m.features(DF)


def test_features(X):
    assert list(X.columns) == ["log_amount", "hour", "distance_from_home_km", "tx_last_24h", "new_device", "foreign_ip"]
    assert X["log_amount"].iloc[0] == pytest.approx(np.log(DF["amount_vnd"].iloc[0]))


def test_robust_z():
    z = m.robust_z(pd.Series([1.0, 2, 3, 4, 100]))
    assert z.iloc[2] == 0 and z.iloc[4] > 30


def test_isolation_beats_random(X):
    ap, p50 = m.evaluate(Y, m.isolation_scores(X), 50)
    assert ap > 5 * Y.mean() and p50 > 0.3
    ap_z, _ = m.evaluate(Y, m.robust_z(X["log_amount"]), 50)
    assert ap > ap_z                                  # multivariate beats a single column rule


def test_lof(X):
    s = m.lof_scores(X)
    assert s.shape == (6000,) and s.min() > 0.5
    ap, _ = m.evaluate(Y, s)
    assert ap > 3 * Y.mean()
    E.check("lof_ap", round(ap, 6))


def test_precision_at_k():
    assert m.precision_at_k([0, 1, 1, 0], [0.1, 0.9, 0.8, 0.2], 2) == 1.0


def test_flag(X):
    flags = m.flag(X, 0.02)
    assert flags.dtype == bool and abs(flags.mean() - 0.02) < 0.005
    assert Y[flags].mean() > 10 * Y.mean()
