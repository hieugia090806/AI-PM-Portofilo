"""Tests for Day 03. Run: python -m pytest -v"""
import numpy as np
import pandas as pd
import pytest
from sklearn.model_selection import train_test_split

import preprocessing as m
from checker import Expected
from mldata import houses_clean

E = Expected(__file__)
DF = houses_clean()
TRAIN, TEST = train_test_split(DF, test_size=0.2, random_state=0)


def test_impute_and_scale():
    tr, te = m.impute_and_scale(TRAIN[["floor", "building_age"]], TEST[["floor", "building_age"]])
    assert not np.isnan(tr).any() and not np.isnan(te).any()
    np.testing.assert_allclose(tr.mean(axis=0), 0, atol=1e-10)
    assert abs(te.mean(axis=0)).max() > 1e-6                  # test is scaled with TRAIN statistics
    E.check("test_means", te.mean(axis=0).round(8))


def test_one_hot():
    tr = pd.DataFrame({"c": ["a", "b", "a"]})
    te = pd.DataFrame({"c": ["b", "z"]})
    a, b, names = m.one_hot(tr, te)
    assert names == ["c_a", "c_b"]
    np.testing.assert_array_equal(b, [[0, 1], [0, 0]])          # unknown "z" -> all zeros


def test_ordinal():
    out = m.ordinal_furnished(pd.Series(["full", "none", "basic"]))
    np.testing.assert_array_equal(out, [2, 0, 1])


def test_preprocessor():
    pre = m.build_preprocessor()
    Xtr, Xte = m.fit_transform_split(pre, TRAIN, TEST)
    assert Xtr.shape == (len(TRAIN), 7 + 12 + 3 + 2)
    assert Xte.shape[1] == Xtr.shape[1]
    assert not np.isnan(Xtr).any()
    names = list(pre.get_feature_names_out())
    assert names[0] == "num__area_m2" and "cat__district_Thu Duc" in names
    E.check("first_row", Xte[0].round(8))


def test_leakage():
    clean, leaky = m.leaky_vs_clean_means(TRAIN, TEST, "area_m2")
    assert clean != pytest.approx(leaky)
    E.check("means", [round(clean, 8), round(leaky, 8)])
