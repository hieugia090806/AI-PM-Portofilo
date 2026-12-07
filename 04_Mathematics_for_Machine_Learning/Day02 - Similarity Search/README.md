# Day 02: Similarity Search 🔎

> **Phase 1: Linear Algebra** · ⏱️ 45 to 60 minutes

## What you will learn

Search engines, recommenders and the vector databases behind LLM apps (pgvector, Milvus) all answer one question: *which stored vector is closest to my query vector?* Today you build a tiny semantic search over product descriptions with **TF IDF vectors** and **cosine similarity**, then reuse distances for a **k nearest neighbours** classifier.

## Concepts

| Concept | Formula |
|---------|---------|
| Vocabulary | sorted list of unique lowercase words |
| Count vector | `x[j]` = how often word `j` appears |
| Inverse document frequency | `idf[j] = ln((1 + N) / (1 + df[j])) + 1`, `df[j]` = number of documents containing word `j` |
| TF IDF | `counts * idf`, then each row scaled to length 1 |
| Cosine similarity | `a · b / (‖a‖ ‖b‖)`, defined as 0 if either vector is all zeros |
| k nearest neighbours | majority label among the `k` closest training rows |

Rare words get a large `idf`, so "airpods" matters more than "the" when ranking.

## Reading from your library 📚

* **EMAI**, Ch. 7 *Natural Language and Finance AI: Vectorization and Time Series* (bag of words, TF IDF, embeddings).
* **ESL** (Elements of Statistical Learning), Sec. 2.3.2 *Nearest Neighbor Methods*.

## Your tasks (in `similarity.py`)

1. `tokenize(text)`: lowercase words using `re.findall(r"[a-z0-9]+", ...)`
2. `build_vocabulary(docs)`
3. `count_vector(text, vocab)`
4. `idf_vector(docs, vocab)`
5. `tfidf_matrix(docs, vocab)`
6. `cosine_similarity(a, b)`
7. `search(query, docs, k)`: indices of the `k` best documents, best first
8. `knn_predict(X_train, y_train, x, k)`

## How to check your work

```bash
cd "Day02 - Similarity Search"
python -m pytest -v
python similarity.py
```

<details>
<summary>💡 Hints</summary>

* `search`: vectorise the query with the **same** vocabulary and idf as the documents, then normalise it.
* Use `np.argsort(-scores, kind="stable")[:k]` so ties keep document order.
* `knn_predict`: `np.bincount(labels).argmax()` gives the most common label (the smallest one on a tie).

</details>

## Stretch goals ⭐

1. Add bigrams ("wireless earbuds") to the vocabulary. Do results improve?
2. Replace TF IDF with random 50 dimensional vectors per word averaged per document. Why is it worse?

## Self-check questions

* Why normalise rows before comparing documents of different lengths?
* What would pgvector store for each row of your `tfidf_matrix`?
