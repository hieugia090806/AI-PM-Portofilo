# Chapter 1 Notes: An Introduction to Large Language Models

Section-by-section study notes on Chapter 1 of *Hands-On Large Language Models* by Jay Alammar and Maarten Grootendorst (book pages 3 to 35). They follow the chapter's order and are written in original wording.

## 1. Opening

- Deep neural networks drove rapid progress in AI from 2012. By the end of that decade GPT-2 could write articles that readers struggled to tell apart from human work.
- ChatGPT arrived in 2022. It gained 1 million active users in five days and 100 million in two months.
- It began as a chatbot but changed how people approach translation, text generation and summarisation. Programmers, teachers and researchers adopted it.
- Its success pushed research towards the technology underneath, **large language models (LLMs)**. Proprietary and public models followed, and some eventually matched ChatGPT.
- The authors see 2023 as the year that transformed their field, **Language AI**.
- LLMs are not new, they are not one single model, and smaller models and other techniques still matter.
- The chapter asks what Language AI is, what LLMs are, where they are used, and how we can use them ourselves.

## 2. What Is Language AI?

- **Artificial intelligence (AI):** computer systems that do tasks associated with human intelligence, such as recognising speech, translating or interpreting images.
- **John McCarthy's definition (2007), paraphrased:** AI is the science and engineering of building intelligent machines, above all intelligent programs. It relates to studying human intelligence with computers, but it need not copy methods found in biology.
- The label is applied loosely. Many computer game characters are called AI although they only follow if-else rules.
- **Language AI:** the subfield concerned with understanding, processing and generating human language. It is often used as a synonym for **natural language processing (NLP)**.
- The authors use the term broadly, so it includes systems that are not LLMs but strengthen them, such as retrieval systems (Chapter 8).

## 3. A Recent History of Language AI

- Text is hard for computers because it is **unstructured**, and its meaning disappears when it is stored as zeros and ones.
- Much of the field's history is therefore a search for structured representations of language.

### 3.1 Bag-of-words

First mentioned around the 1950s and popular from around the 2000s.

1. **Tokenization:** split each sentence into **tokens** (words or subwords). Splitting on spaces is the most common method, but it fails for languages such as Mandarin that do not put spaces between words.
2. **Vocabulary:** collect every unique word across the sentences.
3. **Counting:** record how often each vocabulary word occurs in each sentence.

- The result is a list of numbers called a **vector**, or vector representation.
- **Representation model:** the book's name for a model that turns text into such numbers.
- Bag-of-words is old but not obsolete. Chapter 5 uses it alongside newer models.

### 3.2 Dense vector embeddings

- **Weakness of bag-of-words:** it ignores **semantics**, the meaning of text.
- **Embedding:** a vector that tries to capture the meaning of data.
- **word2vec** (2013) was among the first successful ways to do this. It learned from very large text collections, such as all of Wikipedia.
- **Neural network:** connected layers of nodes that process information. Each connection has a weight, and these weights are the model's **parameters**.

How word2vec learns:

1. Give every vocabulary word a vector of random values, for example 50 numbers.
2. Using word pairs drawn from real text, predict whether they are likely to be neighbours in a sentence.
3. Update the vectors to match the truth. Words that share neighbours end up close together, and words that do not end up further apart.

What the numbers mean:

- As a simplification, imagine each dimension is a property. "Baby" would score high on "newborn" and "human", and "apple" would score low.
- Real dimensions rarely match a concept that a person could name. Together they still translate human language into a form computers can use.
- An embedding has a fixed size.
- **Semantic similarity** can be measured with distance metrics: similar words sit closer together. Chapter 5 covers compressing embeddings into fewer dimensions.

### 3.3 Types of embeddings

- Embeddings exist at different **levels of abstraction**, such as word, sentence and document.
- Bag-of-words represents a whole document. word2vec represents single words.
- Later uses: classification (Chapter 4), clustering (Chapter 5), and semantic search and retrieval-augmented generation (Chapter 8). Chapter 2 covers token embeddings.

### 3.4 Encoding and decoding context with attention

- **Static embeddings:** word2vec gives "bank" one vector, whether it means a financial bank or a river bank. The representation should depend on context.
- **Recurrent neural network (RNN):** a neural network variant that can model sequences.
- RNNs were used in two roles:
  - **Encoder:** represents the input sentence.
  - **Decoder:** generates the output sentence.
- The running example translates "I love llamas" into Dutch, "Ik hou van lama's".
- **Autoregressive:** each new word is generated using all the words generated before it.
- The encoder can take word2vec embeddings as input. It processes them one at a time and produces a single **context embedding** for the decoder.
- **Weakness:** one embedding for the entire input copes poorly with long sentences.
- **Attention** (2014): lets a model focus on the parts of a sequence that are relevant to one another and strengthen their signal. "Lama's" attends strongly to "llamas" and weakly to "I".
- With attention, the decoder receives the **hidden states** of all input words, not only the context embedding.
- **Remaining weakness:** the model still works sequentially, so training cannot be parallelised.

### 3.5 "Attention Is All You Need": the Transformer

- This 2017 paper introduced the **Transformer**, which relies on attention and drops recurrence. It can be trained in parallel, which makes training far faster.
- It stacks encoder blocks and decoder blocks, and it is still autoregressive.

| Part | Contents | Role |
|---|---|---|
| **Encoder block** | Self-attention, then a feedforward neural network | Builds intermediate representations of the input |
| **Decoder block** | Masked self-attention, attention over the encoder's output, then a feedforward neural network | Generates the output, using the relevant parts of the input |

- **Self-attention:** attention between positions within one sequence. It sees the whole sequence at once, both backwards and forwards.
- **Masked self-attention:** the decoder hides later positions so that it cannot use information from the future.
- The Transformer is the basis of BERT, GPT-1 and most models in the book.
- Left for Chapters 2 and 3: multi-head attention, positional embeddings and layer normalization.

### 3.6 Representation models: encoder-only

- The original encoder-decoder Transformer suits translation but does not transfer easily to tasks such as text classification.
- **BERT** (Bidirectional Encoder Representations from Transformers, 2018) keeps only the encoder and focuses on representing language. The base version has 12 encoder blocks.
- **`[CLS]` token:** an extra classification token added to the input. It stands for the whole input and is often used when fine-tuning for tasks such as classification.
- **Masked language modeling:** hide part of the input and train the model to predict it. The task is hard, but it produces more accurate representations (Chapters 2 and 11).
- **Transfer learning:** pretrain a model on general language, then fine-tune it for one task.
- **Benefits:** most training is already done, and fine-tuning usually needs less computing power and data.
- BERT-like models produce embeddings at almost every step, so they also work as **feature extraction** tools without fine-tuning.
- Common uses: classification (Chapter 4), clustering (Chapter 5) and semantic search (Chapter 8).

The book's naming:

| | Representation models | Generative models |
|---|---|---|
| **Architecture** | Encoder-only | Decoder-only |
| **Main purpose** | Represent language, for example as embeddings | Generate text |
| **Usually does not** | Generate text | Get trained to produce embeddings |
| **Look in the figures** | Teal, with a vector icon | Pink, with a chat icon |

The authors stress that the distinction is about purpose, not mainly about architecture.

### 3.7 Generative models: decoder-only

- **GPT** (Generative Pre-trained Transformer, 2018), now called GPT-1, stacks decoder blocks and removes the attention over an encoder.
- It was trained on 7,000 books and Common Crawl, a large collection of web pages.
- **Parameter:** a number in the model that reflects what it has learned about language.
- With everything else equal, more parameters are expected to improve a model's abilities, so models kept growing.

| Model | Parameters |
|---|---|
| GPT-1 | 117 million |
| GPT-2 | 1.5 billion |
| GPT-3 | 175 billion |

- Large generative models are what people usually mean by "LLM", although the book includes representation models too.
- **Completion model:** a generative LLM takes text and tries to continue it.
- **Instruct or chat model:** a generative model fine-tuned to follow directions and answer questions, rather than only continue text.
- **Prompt:** the user's query, to which the model gives the most likely response.
- **Context length, or context window:** the maximum number of tokens a model can process. A large window can hold entire documents. Generated tokens count too, so the context in use grows during generation.

### 3.8 The year of generative AI

- 2023 earned this name because ChatGPT launched to wide use and heavy press attention.
- ChatGPT is the **product**, not the model. It launched on GPT-3.5 and later added stronger models such as GPT-4.
- Open and proprietary models appeared very quickly. Open base models are often called **foundation models** and can be fine-tuned, for example to follow instructions.
- New architectures such as **Mamba** and **RWKV** aim for Transformer-level quality with extra advantages, such as larger context windows or faster inference.
- The book therefore also covers embedding models, encoder-only models and bag-of-words, which can all support LLMs.

## 4. The Moving Definition of a "Large Language Model"

- The common meaning, a large generative decoder-only model, is too narrow. Two questions show why:
  - Is a model with GPT-3's abilities at a tenth of its size no longer "large"?
  - Is a GPT-4-sized model that classifies text, but cannot generate it, not a "language model"?
- Such definitions leave out capable models, and a label does not change how a model behaves.
- "Large" is arbitrary, because today's large model may look small tomorrow.
- **The book's definition:** LLMs also include models that do not generate text and models that run on consumer hardware. It covers some with fewer than 1 billion parameters.

## 5. The Training Paradigm of LLMs

- **Traditional machine learning** takes one step: train a model for one specific task, such as classification.
- **LLMs** usually take at least two steps:

| Step | What happens | Result |
|---|---|---|
| **1. Language modeling (pretraining)** | The model learns grammar, context and language patterns from a huge body of internet text by predicting the next word. This uses most of the computation and time. | A **foundation model**, or **base model**, which generally does not follow instructions |
| **2. Fine-tuning (post-training)** | The pretrained model is trained further on a narrower task | A model adapted to a task or behaviour, such as classification or following instructions |

- Pretraining is beyond the means of most people and organisations. Llama 2, for example, was trained on 2 trillion tokens. Fine-tuning avoids repeating that cost.
- **Pretrained model:** any model that has been through step 1, so fine-tuned models count as well.
- Further fine-tuning steps can align a model with users' preferences (Chapter 12).

## 6. Applications

| Task | Type of problem | Approach | Chapters |
|---|---|---|---|
| Decide whether a customer review is positive or negative | Supervised classification | Encoder-only or decoder-only models, pretrained or fine-tuned | 4, 11 |
| Find common topics in support tickets | Unsupervised classification, with no predefined labels | Encoder-only models group the tickets and decoder-only models name the topics | 5 |
| Find and inspect relevant documents | Semantic search | Give an LLM access to outside information, and improve results with a custom embedding model | 8, 12 |
| Build a chatbot that uses tools and documents | Combination of techniques | Prompt engineering, retrieval-augmented generation and fine-tuning | 6, 8, 12 |
| Suggest recipes from a photo of a fridge | **Multimodal** task | The model takes an image as input and reasons about it | 9 |

Applications are limited partly by imagination. As accuracy improves, creative uses such as role-play and children's stories become more practical.

## 7. Responsible Development and Use

- **Bias and fairness:** training data may contain biases that a model learns, repeats and possibly amplifies. The data is seldom shared, so biases are often found only by testing the model.
- **Transparency and accountability:** people may not know whether they are talking to a human or an LLM. Problems can follow when no human is involved. Medical applications might be regulated as medical devices because they can affect patients.
- **Harmful content:** LLMs can state false information confidently, and they can be used to produce fake news and other misleading material.
- **Intellectual property:** it is unclear whether output belongs to the user, the model's creator, or the author of similar training text. Without access to the training data, use of copyrighted material is hard to detect.
- **Regulation:** governments are beginning to regulate commercial applications. The European AI Act, for example, covers foundation models, including LLMs.

The authors urge readers to keep learning about safe and ethical use.

## 8. Limited Resources Are All You Need

- "Compute" here mostly means the **GPU** (graphics card), which makes training and running LLMs faster and more efficient.
- **VRAM:** the memory on the GPU. More is better, and some models cannot run at all without enough.
- **GPU-poor:** people without a powerful GPU. The book is written for them.
- **Cost example:** Meta used A100-80 GB GPUs for the Llama 2 family. At an assumed $1.50 per hour, 3,311,616 GPU hours come to more than $5,000,000.
- **GPU hours:** training time multiplied by the number of GPUs.
- No single rule gives the VRAM a model needs. It depends on architecture, size, compression, context size and the backend software.
- All the book's code is available in Google Colab. At the time of writing, a free instance offered a T4 GPU with 16 GB of VRAM, the minimum the authors suggest.

## 9. Interfacing with LLMs

Working with LLMs directly also helps in understanding how they work.

| | Proprietary (closed source) models | Open models |
|---|---|---|
| **Definition** | Weights and architecture are not shared publicly | Weights and architecture are shared publicly |
| **Examples** | OpenAI's GPT-4, Anthropic's Claude | Cohere's Command R, Mistral, Microsoft's Phi, Meta's Llama |
| **Access** | Through an **API** (application programming interface), for example OpenAI's Python package | Download and run on your own device |
| **Advantages** | No strong GPU or hosting knowledge needed, commercial support, often better performance because of heavy investment | Full control, no API dependence, can be fine-tuned, suits sensitive data, transparent, supported by communities such as Hugging Face |
| **Disadvantages** | Can be costly, users cannot fine-tune the model themselves, data goes to the provider (a problem for patient data, for example) | Needs powerful hardware, especially for training and fine-tuning, and specific knowledge to set up |

- **What counts as open source is debated.** Some shared models restrict commercial use, which many people say is not truly open source. Training data and source code are also seldom shared.
- The authors prefer open models for the freedom to experiment, look inside and run them locally.

> **Reader's note:** the book describes a licence that forbids commercial use as "permissive". The usual meaning is the opposite: permissive licences such as MIT allow commercial use.

### Open source frameworks

- Hundreds of packages for running LLMs appeared in 2023, so the book teaches principles that transfer between them.
- **Backend packages** load and run LLMs efficiently and have no graphical user interface (GUI). The book's examples are llama.cpp, LangChain and Hugging Face Transformers.
- For a ChatGPT-like interface to a local model, it suggests text-generation-webui, KoboldCpp and LM Studio.

## 10. Generating Your First Text

- The **Hugging Face Hub** is the main place to find and download LLMs. It held more than 800,000 models at the time of writing, covering text, vision, audio and tabular data.
- Hugging Face is also the organisation behind the **Transformers** package.
- The book's main generative model is **Phi-3-mini**:
  - 3.8 billion parameters, small but capable
  - Runs with less than 8 GB of VRAM, or less than 6 GB with **quantization**, a form of compression (Chapters 7 and 12)
  - MIT licence, so commercial use is allowed
- Most examples can be used with other LLMs, because new ones appear often.
- Two things are loaded: the **generative model** and its **tokenizer**, which splits the input into tokens first.

The same workflow, with a different prompt from the book's:

```python
from transformers import AutoModelForCausalLM, AutoTokenizer, pipeline

MODEL_ID = "microsoft/Phi-3-mini-4k-instruct"

tokenizer = AutoTokenizer.from_pretrained(MODEL_ID)
model = AutoModelForCausalLM.from_pretrained(
    MODEL_ID,
    device_map="cuda",       # assumes an NVIDIA GPU
    torch_dtype="auto",
    trust_remote_code=True,  # runs code from the model's repository
)

generate = pipeline(
    "text-generation",
    model=model,
    tokenizer=tokenizer,
    return_full_text=False,
    max_new_tokens=500,
    do_sample=False,
)

prompt = [{"role": "user", "content": "Explain embeddings in one sentence."}]
print(generate(prompt)[0]["generated_text"])
```

This code has not been run as part of these notes.

- **`pipeline`** wraps the model, tokenizer and generation process in one function.
- The first run downloads the model, which can take a few minutes.

| Setting | Meaning |
|---|---|
| `return_full_text=False` | Return only the model's output, without the prompt |
| `max_new_tokens` | Limit the length of the output. Without a limit, some models may continue until the context window is full. |
| `do_sample=False` | Always choose the most probable next token. Chapter 6 covers sampling, which adds creativity. |

- A prompt is a list of dictionaries, one per conversation entry. `role` says who is speaking and `content` holds the text.
- The book's first prompt asks for a joke about chickens, and the model answers with an egg pun.

## 11. Chapter Summary

- LLMs have changed how we approach translation, classification, summarisation and other tasks.
- Language AI moved from bag-of-words to neural network representations, and attention made it possible to encode context.
- Representation models (encoder-only, such as BERT) and generative models (decoder-only, such as GPT) both count as LLMs in this book.
- The chapter also covered applications, ethics, computing resources and a first generated text.
- **Next:** Chapter 2 covers tokenization and embeddings, and Chapter 3 looks inside language models to show how they generate text.

## 12. Figure Guide

| Figure | What it shows |
|---|---|
| 1-1 | Timeline of Language AI |
| 1-2 | Tasks Language AI can perform on text |
| 1-3 to 1-5 | Bag-of-words: splitting into tokens, building a vocabulary, counting words |
| 1-6 | Layers and connections in a neural network |
| 1-7 | Training a network to predict whether two words are neighbours |
| 1-8 | Embedding values pictured as word properties (a simplification) |
| 1-9 | Similar words lying close together |
| 1-10 | Embeddings for different types of input |
| 1-11 to 1-13 | RNN translation: encoder and decoder, autoregressive output, single context embedding |
| 1-14, 1-15 | Attention between words, and its use in the decoder |
| 1-16 | The Transformer as stacked encoders and decoders |
| 1-17, 1-18 | The encoder block, and self-attention across a whole sequence |
| 1-19, 1-20 | The decoder's extra attention layer, and masking of later tokens |
| 1-21 to 1-23 | BERT: architecture, masked language modeling, fine-tuning |
| 1-24, 1-25 | GPT-1's architecture, and the growth of GPT models |
| 1-26, 1-27 | Completing text versus answering questions, and context length |
| 1-28 | Models released in the year of generative AI |
| 1-29, 1-30 | One-step traditional training compared with multistep LLM training |
| 1-31, 1-32 | Using a closed model through an API, and using an open model directly |

## Reference

Alammar, J. and Grootendorst, M. *Hands-On Large Language Models*. O'Reilly Media. Chapter 1.

---

[Back to Chapter 1](./README.md)
