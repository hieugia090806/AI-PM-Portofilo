# FAQ Assistant

An assistant that matches a customer's question to the right entry in a company's list of frequently asked questions (FAQ), then writes a short reply. The project compares two ways of representing text, bag-of-words and embeddings, and measures how much the choice affects accuracy.

**Status:** Planned. No results are available yet.

## Problem

Customers rarely use the same wording as a company's FAQ. "Where is my parcel?" and "How do I track my order?" ask for the same thing but share almost no words. A system that only looks for shared words is likely to miss the match, leaving the customer without an answer or a staff member with a repetitive request.

## Objectives

1. Build a simple baseline that matches questions by the words they share.
2. Build a second matcher that compares questions by meaning.
3. Measure both on the same labelled test questions.
4. Generate a short, polite reply based on the matched FAQ answer.
5. Recommend an approach for a small business, including its limitations.

**Main question:** When customers phrase a question in their own words, how much better do embeddings find the right answer than simple word counts?

## How It Works

```mermaid
flowchart LR
    Q[Customer question] --> A[Bag-of-words matcher]
    Q --> B[Embedding matcher]
    F[FAQ entries] --> A
    F --> B
    A --> C[Accuracy comparison]
    B --> C
    B --> M[Matched FAQ answer]
    M --> G[Phi-3-mini]
    G --> R[Short reply]
```

| Stage | Method | Purpose |
|---|---|---|
| **Baseline** | Bag-of-words with cosine similarity | Match questions by shared words |
| **Improvement** | Sentence embeddings with cosine similarity | Match questions by meaning |
| **Reply** | Phi-3-mini, a small open generative model | Turn the matched answer into a short reply |

The diagram uses the embedding matcher for replies because it is expected to perform better. The results will confirm or change that choice.

## Data

The dataset will be written for this project and describes a fictional online shop. It contains no real customer information.

| File | Contents |
|---|---|
| `faq.csv` | 10 FAQ entries, each with an ID, a question and an answer |
| `test_questions.csv` | 30 test questions, three per FAQ entry, each labelled with the correct entry ID |

The test questions will mix wording close to the FAQ with completely different wording.

## Technology

| Tool | Use |
|---|---|
| **Python** and **Google Colab** | Development environment, with a free GPU for the reply stage |
| **pandas** | Loading the data and presenting results |
| **scikit-learn** | Bag-of-words and cosine similarity |
| **Sentence Transformers** | Embeddings, for example with `all-MiniLM-L6-v2` |
| **Hugging Face Transformers** | Running Phi-3-mini |

## Evaluation

| Measure | Method |
|---|---|
| **Matching accuracy** | Percentage of the 30 test questions matched to the correct FAQ entry, reported for each matcher |
| **Reply quality** | Manual review of whether each reply is consistent with the FAQ answer, with nothing invented |

Incorrect matches will also be reviewed individually to understand why each method fails.

## Project Plan

- [ ] Write the FAQ entries and labelled test questions
- [ ] Build the bag-of-words matcher
- [ ] Build the embedding matcher
- [ ] Compare both matchers on the same test questions
- [ ] Generate replies from the matched answers with Phi-3-mini
- [ ] Review the errors and generated replies by hand
- [ ] Record the results and write a short conclusion

## Planned Structure

These files will be added as the project progresses.

```text
FAQ Assistant/
├── README.md               # Project overview
├── faq_assistant.ipynb     # Code, results and discussion
├── faq.csv                 # FAQ entries
└── test_questions.csv      # Labelled test questions
```

## Results

To be added when the project is complete.

| Matcher | Correct matches (out of 30) | Accuracy |
|---|---|---|
| Bag-of-words | Pending | Pending |
| Embeddings | Pending | Pending |

## Limitations

- The dataset is small and written by one person, so the results will show a pattern rather than prove one.
- The planned version always returns the closest FAQ entry, even when no entry answers the question.
- Generated replies can contain mistakes, so a person should review them before any real use.

## Background

This project applies ideas from Chapter 1 of *Hands-On Large Language Models* by Jay Alammar and Maarten Grootendorst. The related theory is summarised in the [Chapter 1 notes](../README.md#part-1-theory).

---

[Back to Chapter 1](../README.md) | [Back to portfolio overview](../../../README.md)
