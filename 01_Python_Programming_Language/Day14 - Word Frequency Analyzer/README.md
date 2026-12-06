# Day 14: Word Frequency Analyzer 📊

> **Phase 2: Intermediate** · Level: Intermediate · Time: about 1.5 hours

## What you will build

A text analyzer that finds the most common words in a document, groups words by length and builds an index. The real goal: write **compact, Pythonic code** with comprehensions, `zip`, `lambda` and the `collections` module.

```
Top 5 words:
  data         4
  code         3
  good         3
  python       3
  model        2
```

## Concepts you will learn

| Concept | Quick example |
|---------|---------------|
| List / set / dict comprehensions | `[w for w in words if len(w) > 3]` |
| Nested comprehensions | `[x for row in matrix for x in row]` |
| Generator expressions | `sum(len(w) for w in words)` (no list in memory) |
| `zip` and `zip(*...)` | `dict(zip(names, scores))`; `list(zip(*matrix))` transposes |
| `lambda` and sort keys | `sorted(pairs, key=lambda p: (-p[1], p[0]))` |
| `collections.Counter` | `Counter(words).most_common(3)` |
| `collections.defaultdict` | `groups = defaultdict(list)`; `groups[k].append(v)` |
| `string.punctuation` | All punctuation characters, handy for cleaning |

## Your tasks (in `word_freq.py`)

1. `tokenize(text)`: lower case words with punctuation removed from **both ends** of each word (`"Hello,"` gives `"hello"`, `"don't"` stays `"don't"`). Drop empty strings.
2. `word_counts(words, stopwords=frozenset())`: a `Counter` of words that are not stopwords.
3. `top_words(text, n=5, stopwords=STOPWORDS)`: list of `(word, count)`, most frequent first; ties sorted alphabetically.
4. `group_by_length(words)`: `{length: sorted list of unique words}` built with `defaultdict(set)`; return a normal `dict` with keys in ascending order.
5. `first_letter_counts(words)`: a **dict comprehension** `{letter: number of words starting with it}`.
6. `flatten(nested)`: one level flatten with a nested comprehension.
7. `transpose(matrix)`: rows become columns, with `zip(*matrix)`; return a list of lists.
8. `scoreboard(names, scores)`: `dict` from two lists using `zip`; lists of different lengths raise `ValueError`.

## How to check your work

```bash
cd "Day14 - Word Frequency Analyzer"
python -m pytest -v
python word_freq.py
```

<details>
<summary>💡 Hints</summary>

* `tokenize`: `[w.strip(string.punctuation) for w in text.lower().split()]` and then filter out empty ones. You can do it in **one** comprehension using the walrus operator `:=` if you want a challenge.
* Ties: sort by `(-count, word)` so bigger counts come first, then A to Z.
* `zip(..., strict=True)` (Python 3.10+) raises `ValueError` automatically when lengths differ.

</details>

## Stretch goals ⭐

1. Read a real `.txt` file (a book from Project Gutenberg) and print the top 20 words.
2. Compute **bigrams** (pairs of neighbour words) with `zip(words, words[1:])` and find the most common ones.
3. Print a horizontal bar chart of the top words using `█`.

## Self-check questions

* When should you **not** use a comprehension (hint: side effects, readability)?
* What is the difference between `[x for x in data]` and `(x for x in data)`?
* Why does `defaultdict(list)` save you an `if key not in d` check?
