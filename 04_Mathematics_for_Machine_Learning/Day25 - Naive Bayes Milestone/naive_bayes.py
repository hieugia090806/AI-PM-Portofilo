"""Day 25 (milestone): A multinomial Naive Bayes spam filter from scratch.

Fill in every TODO, then run: python -m pytest -v
"""
import re

import numpy as np

TRAIN = [
    ("Congratulations you won a free iPhone claim your prize now", "spam"),
    ("URGENT your account is locked click this link to verify", "spam"),
    ("Win cash now text WIN to 8888 free entry", "spam"),
    ("Free voucher 500k claim now limited offer", "spam"),
    ("You have been selected for a cash prize call now", "spam"),
    ("Cheap loan approved instantly no documents click link", "spam"),
    ("Claim your free gift card today only click now", "spam"),
    ("Final notice your parcel is held pay fee via link", "spam"),
    ("Exclusive offer win a free trip to Da Nang reply YES", "spam"),
    ("Earn money from home click the link to join now", "spam"),
    ("Are we still meeting for coffee at 3pm", "ham"),
    ("Can you send me the lecture notes for COS30082", "ham"),
    ("Mom says dinner is ready come home soon", "ham"),
    ("The group meeting moved to Friday in the library", "ham"),
    ("Thanks for the help with the assignment today", "ham"),
    ("I will call you when I get to the station", "ham"),
    ("Did you finish the SQL lab yet", "ham"),
    ("Happy birthday hope you have a great day", "ham"),
    ("Let's study for the statistics test tomorrow morning", "ham"),
    ("Your Grab driver is arriving in 2 minutes", "ham"),
    ("Can we move our call to tonight", "ham"),
    ("The football match starts at 7 see you there", "ham"),
]
TEST = [
    ("Click now to claim your free prize", "spam"),
    ("Win a free voucher reply now", "spam"),
    ("Urgent verify your account at this link", "spam"),
    ("Cash loan approved call now", "spam"),
    ("See you at the library tomorrow", "ham"),
    ("Can you send me the notes for the test", "ham"),
    ("Dinner at home tonight with mom", "ham"),
    ("Are you coming to the meeting on Friday", "ham"),
]


def tokenize(text):
    """Lowercase words matched by [a-z0-9]+."""
    # TODO
    raise NotImplementedError("TODO: implement this")


class NaiveBayes:
    """Multinomial Naive Bayes with Laplace (add alpha) smoothing."""

    def __init__(self, alpha=1.0):
        self.alpha = alpha

    def count_matrix(self, messages):
        """(n_messages, |vocab_|) word counts; words outside the vocabulary are ignored."""
        # TODO
        raise NotImplementedError("TODO: implement this")

    def fit(self, messages, labels):
        """Learn classes_ (sorted), vocab_ (sorted unique words), class_log_prior_ and feature_log_prob_.
        Return self."""
        labels = np.asarray(labels)
        # TODO
        raise NotImplementedError("TODO: implement this")
        return self

    def predict_log_scores(self, messages):
        """(n_messages, n_classes) array of log P(c) + Σ count_w log P(w | c)."""
        # TODO
        raise NotImplementedError("TODO: implement this")

    def predict(self, messages):
        """Predicted class label for each message (NumPy array)."""
        # TODO
        raise NotImplementedError("TODO: implement this")

    def score(self, messages, labels):
        """Accuracy as a float."""
        # TODO
        raise NotImplementedError("TODO: implement this")


def top_spam_words(model, k=5):
    """The k vocabulary words with the largest log P(w | spam) - log P(w | ham), most spammy first."""
    # TODO
    raise NotImplementedError("TODO: implement this")


if __name__ == "__main__":
    texts, labels = zip(*TRAIN)
    model = NaiveBayes().fit(texts, labels)
    test_texts, test_labels = zip(*TEST)
    print("test accuracy:", model.score(test_texts, test_labels))
    print("most spammy words:", top_spam_words(model, 8))
    for msg in ["free coffee voucher click now", "coffee after the lab tomorrow?"]:
        print(f"{msg!r:36} -> {model.predict([msg])[0]}")
