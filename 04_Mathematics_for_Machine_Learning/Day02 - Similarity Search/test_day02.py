"""Tests for Day 02. Run: python -m pytest -v"""
import numpy as np
import pytest

import similarity as m
from checker import Expected

E = Expected(__file__)


def test_tokenize_and_vocab():
    assert m.tokenize("Noise-cancelling, WIRELESS!") == ["noise", "cancelling", "wireless"]
    vocab = m.build_vocabulary(m.PRODUCTS)
    assert vocab == sorted(set(vocab))
    E.check("vocab", vocab)


def test_count_vector():
    vocab = ["battery", "laptop", "long"]
    np.testing.assert_allclose(m.count_vector("Long long battery, no laptop? laptop!", vocab), [1, 2, 2])
    np.testing.assert_allclose(m.count_vector("nothing here", vocab), [0, 0, 0])


def test_idf():
    vocab = m.build_vocabulary(m.PRODUCTS)
    idf = m.idf_vector(m.PRODUCTS, vocab)
    assert idf[vocab.index("with")] < idf[vocab.index("foldable")]   # common word, smaller weight
    E.check("idf", idf)


def test_tfidf_rows_have_length_one():
    vocab = m.build_vocabulary(m.PRODUCTS)
    X = m.tfidf_matrix(m.PRODUCTS, vocab)
    assert X.shape == (len(m.PRODUCTS), len(vocab))
    np.testing.assert_allclose(np.linalg.norm(X, axis=1), 1)
    E.check("tfidf_row0", X[0])


def test_cosine_similarity():
    assert m.cosine_similarity(np.array([1.0, 0]), np.array([2.0, 0])) == pytest.approx(1)
    assert m.cosine_similarity(np.array([1.0, 0]), np.array([0, 3.0])) == pytest.approx(0)
    assert m.cosine_similarity(np.zeros(3), np.ones(3)) == 0.0


def test_search():
    assert m.search("wireless noise cancelling", m.PRODUCTS, k=2) == [0, 2] or \
        m.search("wireless noise cancelling", m.PRODUCTS, k=2) == [2, 0]
    assert m.search("gaming laptop graphics", m.PRODUCTS, k=1) == [1]
    E.check("search_battery", m.search("long battery life", m.PRODUCTS, k=3))


def test_knn():
    rng = np.random.default_rng(2)
    X0 = rng.normal([0, 0], 0.5, (20, 2))
    X1 = rng.normal([3, 3], 0.5, (20, 2))
    X, y = np.vstack([X0, X1]), np.array([0] * 20 + [1] * 20)
    assert m.knn_predict(X, y, [0.2, -0.1], k=5) == 0
    assert m.knn_predict(X, y, [2.8, 3.1], k=5) == 1
    assert m.knn_predict([[0], [1], [10], [11]], [0, 0, 1, 1], [5.5], k=4) == 0   # tie: smallest label
