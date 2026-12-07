# Day 13: Text Classification 💬

> **Phase 3: Classification** · ⏱️ 60 minutes

## What you will learn

You built a Naive Bayes spam filter from scratch in maths Day 25. Today you do the same job the industry way: a **vectoriser** turns 1,500 product reviews into a sparse word count matrix, and a classifier predicts whether a review is positive or negative. You compare **Multinomial Naive Bayes** with **logistic regression**, try **bigrams** ("very bad" is not "very" + "bad"), and look inside the model to find the most positive and most negative words. This is the classic baseline every NLP project should beat before reaching for a large language model.

## Concepts

| Tool | What it does |
|------|--------------|
| `CountVectorizer()` | vocabulary from the training texts, then a sparse matrix of word counts |
| `TfidfVectorizer()` | counts reweighted so common words matter less (maths Day 02) |
| `ngram_range=(1, 2)` | also count pairs of neighbouring words |
| `min_df=2` | ignore words that appear in fewer than 2 documents |
| `MultinomialNB(alpha=1.0)` | Naive Bayes with Laplace smoothing (your Day 25) |
| Macro F1 | average of the F1 of each class, so the smaller class counts equally |

## Reading from your library 📚

* **IMLP**, Ch. 7 *Working with Text Data* (bag of words, stop words, tf idf, n grams, inspecting coefficients).
* **HOML**, Ch. 3 *Classification* (exercise: building a spam classifier) for a second worked example.

## Your tasks (in `text_clf.py`)

1. `load_binary_reviews()`: drop neutral reviews; `y = 1` for positive
2. `nb_pipeline(ngram_range)`: `CountVectorizer(ngram_range, min_df=2)` → `MultinomialNB()`
3. `logreg_pipeline(ngram_range)`: `TfidfVectorizer(ngram_range, min_df=2)` → `LogisticRegression(max_iter=2000)`
4. `macro_f1(pipe, X_train, X_test, y_train, y_test)`
5. `top_words(pipe, k)`: `(most_positive, most_negative)` word lists from a fitted logistic pipeline
6. `predict_sentiment(pipe, texts)`: list of `"positive"` / `"negative"`

## How to check your work

```bash
cd "Day13 - Text Classification"
python -m pytest -v
python text_clf.py
```

<details>
<summary>💡 Hints</summary>

* The pipeline's first step knows the words: `pipe[0].get_feature_names_out()`; the last step holds `coef_[0]`.
* `np.argsort(coef)[::-1][:k]` gives the indices of the largest weights.

</details>

## Stretch goals ⭐

1. Add the neutral class back and train a 3 class model. Which class is hardest, and why?
2. Print the reviews the model gets most wrong (highest probability for the wrong class). Are some labels arguably wrong?

## Self-check questions

* Why must the vectoriser be fitted on the training texts only?
* "not good" contains "good". How do bigrams help here, and what is their cost?
