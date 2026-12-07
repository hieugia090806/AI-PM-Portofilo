"""Day 02: Similarity search with TF IDF and cosine similarity, plus k nearest neighbours.

Fill in every TODO, then run: python -m pytest -v
"""
import re

import numpy as np

PRODUCTS = [
    "Wireless earbuds with noise cancelling and long battery life",
    "Gaming laptop with fast graphics card and RGB keyboard",
    "Noise cancelling over ear headphones, wireless, foldable",
    "Lightweight laptop for students with long battery life",
    "Mechanical keyboard with RGB lighting for gaming",
    "Smart watch with heart rate monitor and long battery",
]


def tokenize(text):
    """Lowercase the text and return the list of words matched by [a-z0-9]+."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def build_vocabulary(docs):
    """Sorted list of the unique tokens in all documents."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def count_vector(text, vocab):
    """Float array of len(vocab): how many times each vocabulary word appears in text.
    Words not in the vocabulary are ignored."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def idf_vector(docs, vocab):
    """idf[j] = ln((1 + N) / (1 + df[j])) + 1 where df[j] is the number of docs containing word j."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def tfidf_matrix(docs, vocab):
    """(n_docs, len(vocab)) matrix: counts * idf, then every row scaled to length 1."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def cosine_similarity(a, b):
    """Cosine similarity of two vectors as a float; 0.0 if either vector is all zeros."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def search(query, docs, k=3):
    """Indices (list of int) of the k documents most similar to the query, best first.
    Ties keep the original document order."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def knn_predict(X_train, y_train, x, k=3):
    """Predict the label of x as the most common label among its k nearest training rows (Euclidean).
    On a tie return the smallest label. Labels are non negative ints."""
    # TODO
    raise NotImplementedError("TODO: implement this")


if __name__ == "__main__":
    for q in ["wireless noise cancelling", "laptop battery", "rgb gaming keyboard"]:
        print(f"{q!r:30} ->", [PRODUCTS[i][:35] for i in search(q, PRODUCTS, k=2)])
