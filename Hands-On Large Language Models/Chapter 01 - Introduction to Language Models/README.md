# Chapter 1: Introduction to Language Models

This folder contains my work on the opening chapter of *Hands-On Large Language Models* by Jay Alammar and Maarten Grootendorst, titled "An Introduction to Large Language Models" in the book.

**Status:** In progress

**Contents**

- [Part 1: Theory](#part-1-theory)
- [Part 2: Small Project](#part-2-small-project)

## Part 1: Theory

### Overview

The chapter sets out the background for the rest of the book. It traces how computers have come to represent and generate language, explains what the term "large language model" (LLM) covers, and ends with running a small open model in Python.

It addresses four questions:

1. What is Language AI?
2. What is a large language model?
3. Where are LLMs useful?
4. How can we run and use one ourselves?

### Key Concepts

#### From word counts to Transformers

Each step in this history addresses a weakness in the one before it.

| Approach | Main idea | Limitation |
|---|---|---|
| **Bag-of-words** | Represent a text by counting its words | Ignores meaning |
| **word2vec** (2013) | Learn dense vectors (embeddings) from neighbouring words | Gives a word the same vector in every context |
| **RNN encoder-decoder** | Process text as a sequence, one token at a time | Compresses the whole input into a single vector, which weakens on long sentences |
| **RNN with attention** (2014) | Let the decoder focus on the most relevant input words | Still sequential, so training cannot be parallelised |
| **Transformer** (2017) | Replace recurrence with attention | Trains in parallel, and underpins most current LLMs |

#### Two families of models

| | Representation models | Generative models |
|---|---|---|
| **Architecture** | Encoder-only | Decoder-only |
| **Example** | BERT | GPT family |
| **Main output** | Embeddings | Text |
| **Typical uses** | Classification, clustering, semantic search | Chat, summarisation, content generation |

The book counts both families as LLMs. It treats "large" as a moving target rather than a fixed size.

#### How LLMs are trained

1. **Pretraining** teaches a model general language patterns from a very large body of text. The result is a base, or foundation, model. This stage uses most of the computing power.
2. **Fine-tuning** adapts that model to a narrower goal, such as following instructions or classifying text, at a much lower cost.

#### Proprietary and open models

| | Proprietary models | Open models |
|---|---|---|
| **Access** | Through a provider's API | Downloaded weights, run on your own hardware |
| **Strengths** | No GPU or hosting needed | Full control, private data stays local, can be fine-tuned |
| **Trade-offs** | Usage cost, data shared with the provider, less control | Needs suitable hardware and technical knowledge |

#### Responsible use

The chapter highlights five concerns to consider when building with LLMs: bias, transparency, harmful or incorrect output, intellectual property, and regulation.

### Key Terms

| Term | Meaning |
|---|---|
| **Token** | A unit of text, such as a word or part of a word, that a model processes |
| **Embedding** | A numerical vector that captures aspects of meaning |
| **Attention** | A mechanism that weighs how relevant parts of a text are to one another |
| **Autoregressive** | Generating one token at a time, using the earlier tokens as input |
| **Context window** | The maximum number of tokens a model can handle at once |
| **Parameters** | The numerical values a model learns during training |

### Book Exercise

The chapter's exercise generates text with **Phi-3-mini**, a 3.8-billion-parameter open model, using the Hugging Face Transformers library. The authors provide a [Chapter 1 notebook](https://github.com/HandsOnLLM/Hands-On-Large-Language-Models/tree/main/chapter01) that can run on a free Google Colab GPU.

### Learning Checklist

- [ ] Explain how bag-of-words, word2vec and Transformers represent text differently
- [ ] Describe the problem that attention solves
- [ ] Compare representation models with generative models
- [ ] Distinguish pretraining from fine-tuning
- [ ] Weigh a proprietary model against an open model for a given use case
- [ ] Load a model and its tokenizer, then generate text in Python

## Part 2: Small Project

### FAQ Assistant: Three Approaches to Language

**Status:** Planned

**Project folder:** [FAQ Assistant](./FAQ%20Assistant/)

#### Goal

Build a small assistant that matches a customer's question to the right entry in a list of frequently asked questions (FAQ), then writes a short reply. The project applies three ideas from Part 1 to one task: bag-of-words, embeddings and text generation.

**Question to answer:** When customers phrase a question in their own words, how much better do embeddings find the right answer than simple word counts?

#### Why it matters

Customers rarely use the same wording as a company's FAQ. "Where is my parcel?" and "How do I track my order?" ask for the same thing but share almost no words. This makes the limitation of word counting easy to see and measure.

#### Approach

| Step | Technique | Role |
|---|---|---|
| 1. Baseline | Bag-of-words | Match questions by the words they share |
| 2. Improvement | Embeddings from a small representation model | Match questions by meaning |
| 3. Reply | Phi-3-mini, a generative model | Turn the matched FAQ answer into a short, polite reply |

#### Data

A small dataset written for this project, about a fictional online shop:

- 10 FAQ entries, each with a question and an answer
- 30 test questions, three per entry, each labelled with the correct entry
- A mix of similar wording and completely different wording

#### Suggested tools

- Python in Google Colab, using a free GPU for step 3
- scikit-learn for bag-of-words and cosine similarity
- Sentence Transformers for embeddings, for example `all-MiniLM-L6-v2`
- Hugging Face Transformers for Phi-3-mini

#### Tasks

- [ ] Write the FAQ entries and labelled test questions
- [ ] Build the bag-of-words matcher
- [ ] Build the embedding matcher
- [ ] Compare both matchers on the same test questions
- [ ] Generate replies from the matched answers with Phi-3-mini
- [ ] Review the errors and generated replies by hand
- [ ] Record the results and write a short conclusion

#### Evaluation

| Measure | How it is checked |
|---|---|
| **Matching accuracy** | Percentage of the 30 test questions matched to the correct FAQ entry, for each matcher |
| **Reply quality** | Manual review: is the reply consistent with the FAQ answer, with nothing invented? |

#### Expected deliverables

All project files are kept in the [FAQ Assistant](./FAQ%20Assistant/) folder.

- A notebook that runs from start to finish
- The FAQ and test question files
- A results table comparing both matchers
- A short conclusion: which approach to recommend for a small business, and its limitations

#### Results

To be added when the project is complete.

## Reference

Alammar, J. and Grootendorst, M. *Hands-On Large Language Models*. O'Reilly Media. Chapter 1.

The summaries on this page are written in original wording for study purposes.

---

[Back to portfolio overview](../../README.md)
