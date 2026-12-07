"""Day 13: Sentiment classification of product reviews with bag of words models.

Fill in every TODO, then run: python -m pytest -v
"""
import sys
from pathlib import Path

import numpy as np
from sklearn.feature_extraction.text import CountVectorizer, TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import f1_score
from sklearn.model_selection import train_test_split
from sklearn.naive_bayes import MultinomialNB
from sklearn.pipeline import make_pipeline

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))  # find mldata.py when run directly
from mldata import load  # noqa: E402


def load_binary_reviews():
    """(texts Series, y Series) without the neutral reviews; y = 1 for positive, 0 for negative."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def nb_pipeline(ngram_range=(1, 1)):
    """make_pipeline(CountVectorizer(ngram_range=ngram_range, min_df=2), MultinomialNB())"""
    # TODO
    raise NotImplementedError("TODO: implement this")


def logreg_pipeline(ngram_range=(1, 1)):
    """make_pipeline(TfidfVectorizer(ngram_range=ngram_range, min_df=2), LogisticRegression(max_iter=2000))"""
    # TODO
    raise NotImplementedError("TODO: implement this")


def macro_f1(pipe, X_train, X_test, y_train, y_test):
    """Fit pipe on the training texts and return the macro F1 on the test texts (float)."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def top_words(pipe, k=8):
    """(k most positive words, k most negative words) of a FITTED logreg_pipeline, strongest first."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def predict_sentiment(pipe, texts):
    """List of "positive" / "negative" for each text."""
    # TODO
    raise NotImplementedError("TODO: implement this")


if __name__ == "__main__":
    X, y = load_binary_reviews()
    parts = train_test_split(X, y, test_size=0.25, stratify=y, random_state=0)
    for name, pipe in [("NB unigrams", nb_pipeline()), ("NB 1-2 grams", nb_pipeline((1, 2))),
                       ("LogReg unigrams", logreg_pipeline()), ("LogReg 1-2 grams", logreg_pipeline((1, 2)))]:
        print(f"{name:17} macro F1 {macro_f1(pipe, *parts):.3f}")
    lr = logreg_pipeline((1, 2)).fit(parts[0], parts[2])
    pos, neg = top_words(lr, 6)
    print("positive words:", pos)
    print("negative words:", neg)
    print(predict_sentiment(lr, ["Fast delivery, love the screen", "Broken after a week, waste of money"]))
