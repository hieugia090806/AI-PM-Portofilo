"""Tests for Day 25. Run: python -m pytest -v"""
import numpy as np
import pytest

import naive_bayes as m
from checker import Expected

E = Expected(__file__)

TEXTS, LABELS = map(list, zip(*m.TRAIN))
TEST_TEXTS, TEST_LABELS = map(list, zip(*m.TEST))


@pytest.fixture
def model():
    return m.NaiveBayes().fit(TEXTS, LABELS)


def test_tokenize():
    assert m.tokenize("WIN cash, now!!! 8888") == ["win", "cash", "now", "8888"]


def test_fit_shapes(model):
    assert list(model.classes_) == ["ham", "spam"]
    assert model.vocab_ == sorted(set(model.vocab_))
    assert model.feature_log_prob_.shape == (2, len(model.vocab_))
    np.testing.assert_allclose(np.exp(model.feature_log_prob_).sum(axis=1), 1)
    np.testing.assert_allclose(np.exp(model.class_log_prior_), [12 / 22, 10 / 22])


def test_smoothing():
    tiny = m.NaiveBayes(alpha=1).fit(["a a b", "c"], ["x", "y"])
    assert tiny.vocab_ == ["a", "b", "c"]
    np.testing.assert_allclose(np.exp(tiny.feature_log_prob_), [[3 / 6, 2 / 6, 1 / 6], [1 / 4, 1 / 4, 2 / 4]])


def test_count_matrix_ignores_unknown(model):
    X = model.count_matrix(["free free zzzunknown"])
    assert X.sum() == 2


def test_predict_and_score(model):
    scores = model.predict_log_scores(TEST_TEXTS)
    assert scores.shape == (8, 2)
    assert list(model.predict(["claim your free prize now"])) == ["spam"]
    assert list(model.predict(["see you at the library"])) == ["ham"]
    acc = model.score(TEST_TEXTS, TEST_LABELS)
    assert acc >= 0.875
    E.check("test_predictions", list(model.predict(TEST_TEXTS)))
    E.check("log_scores_first", scores[0])


def test_top_spam_words(model):
    words = m.top_spam_words(model, 5)
    assert len(words) == 5
    assert "now" in words or "free" in words
    E.check("top_words", words)
