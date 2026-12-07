"""Tests for Day 13. Run: python -m pytest -v"""
import pytest
from sklearn.model_selection import train_test_split

import text_clf as m
from checker import Expected

E = Expected(__file__)


@pytest.fixture(scope="module")
def parts():
    X, y = m.load_binary_reviews()
    return train_test_split(X, y, test_size=0.25, stratify=y, random_state=0)


def test_load():
    X, y = m.load_binary_reviews()
    assert len(X) == 1294 and set(y.unique()) == {0, 1}
    assert y.sum() == 942


def test_pipelines(parts):
    nb = m.macro_f1(m.nb_pipeline(), *parts)
    lr = m.macro_f1(m.logreg_pipeline(), *parts)
    nb2 = m.macro_f1(m.nb_pipeline((1, 2)), *parts)
    assert min(nb, lr, nb2) > 0.75
    assert m.nb_pipeline((1, 2))[0].ngram_range == (1, 2)
    E.check("f1", [round(nb, 6), round(lr, 6), round(nb2, 6)])


def test_top_words(parts):
    lr = m.logreg_pipeline().fit(parts[0], parts[2])
    pos, neg = m.top_words(lr, 8)
    assert len(pos) == 8 and len(neg) == 8
    assert "great" in pos or "excellent" in pos or "amazing" in pos
    assert "terrible" in neg or "broken" in neg or "awful" in neg
    E.check("words", [pos, neg])


def test_predict_sentiment(parts):
    lr = m.logreg_pipeline((1, 2)).fit(parts[0], parts[2])
    out = m.predict_sentiment(lr, ["excellent quality, highly recommend", "terrible, broken, waste of money"])
    assert out == ["positive", "negative"]
