# 📐 Mathematics for Machine Learning in 30 Days

A 30 day, project based course that comes after [`03_Data_Analysis_with_Numpy_and_Pandas`](../03_Data_Analysis_with_Numpy_and_Pandas) and prepares you for Machine Learning and Deep Learning. You will not solve equations by hand: every idea becomes **NumPy code** with a real application, from semantic search and PageRank to a spam filter and a neural network written from scratch.

## How each day works

Every `DayXX` folder contains:

* **`README.md`**: the maths in plain words and formulas, a **Reading** section pointing to the exact chapters of the books in your library, your tasks, hints, stretch goals and self-check questions.
* **a starter `.py` file**: function skeletons with `TODO` comments. You write the code.
* **`test_dayXX.py`** + **`expected.json`**: grade yourself. Many tests check your maths against an independent method (a numerical derivative, `np.linalg`, a simulation), so passing really means you got it right.

```bash
pip install -r requirements.txt
cd "Day01 - Vectors as Data"
python -m pytest -v          # all green ✅ = day done
python vectors.py            # every file also runs on its own and prints a demo
```

Every test suite was checked against a reference solution on **NumPy 2.1 and NumPy 2.5**. Stuck? Read the 💡 Hints first, then ask Claude for a hint rather than the answer.

## One time setup

```bash
python --version                 # Python 3.11 or newer
pip install -r requirements.txt  # numpy and pytest (matplotlib is optional, for the plotting stretch goals)
```

## Your library 📚

Each Day's **Reading** section points to these books (from your Google Drive folder) plus a few free videos:

| Short name | Book | Best for |
|------------|------|----------|
| **EMAI** | *Essential Math for AI*, Hala Nelson (O'Reilly) | intuition and the link from maths to AI systems |
| **ESL** | *The Elements of Statistical Learning*, Hastie, Tibshirani, Friedman | regression, regularisation, model selection, neural networks |
| **IMS** | *Introduction to Mathematical Statistics*, Hogg, McKean, Craig | probability, distributions, likelihood, tests |
| **PDA** | *Python for Data Analysis*, Wes McKinney (O'Reilly) | NumPy details (Appendix A) |

Videos: 3Blue1Brown *Essence of Linear Algebra*, *Essence of Calculus* and *Neural Networks*; Andrej Karpathy, *building micrograd*.

Chapter and section numbers follow the common editions (ESL 2nd edition, IMS 7th or 8th edition). If your copy differs, look the section title up in the table of contents.

## Roadmap

### Phase 1: Linear Algebra (Days 01 to 10)

| Day | Topic | Application |
|-----|-------|-------------|
| 01 | Vectors as Data | songs as feature vectors, distances, angles |
| 02 | Similarity Search | TF IDF search engine, cosine similarity, kNN |
| 03 | Matrices as Transformations | rotate, scale, shear, translate a 2D shape |
| 04 | Matrix Multiplication in Practice | matmul by hand, dense layer, weather Markov chain |
| 05 | Systems of Equations | Gaussian elimination, rank, conditioning, coffee blend |
| 06 | Least Squares | apartment prices, polynomial fitting, projections |
| 07 | Eigenvectors and PageRank | power iteration, ranking a university website |
| 08 | Orthogonality and QR | Gram Schmidt, QR least squares, debiasing word vectors |
| 09 | SVD and Image Compression | low rank approximation, Eckart Young |
| 10 | PCA | 🏁 milestone: PCA from scratch on laptop specs |

### Phase 2: Calculus and Optimisation (Days 11 to 18)

| Day | Topic | Application |
|-----|-------|-------------|
| 11 | Derivatives in Code | numerical derivatives, Newton's method, best bubble tea price |
| 12 | Gradients | gradient checking, Jacobians, mountain slopes |
| 13 | Chain Rule and Backpropagation | computational graphs, a neuron that learns OR |
| 14 | Gradient Descent | learning rates, Rosenbrock, delivery hub location |
| 15 | Integrals and Area | Riemann, trapezoid, Simpson, Monte Carlo, ROC AUC |
| 16 | Taylor Series and Approximation | series, local approximations, Newton vs gradient descent |
| 17 | Hessians and Convexity | saddle points, convexity, Newton for logistic regression |
| 18 | Mini Autograd | 🏁 milestone: your own `backward()` engine |

### Phase 3: Probability and Statistics (Days 19 to 25)

| Day | Topic | Application |
|-----|-------|-------------|
| 19 | Probability by Simulation | birthday paradox, ad survey, Monty Hall |
| 20 | Random Variables and Distributions | binomial, Poisson, normal; call centre staffing |
| 21 | Bayes' Theorem | medical tests, Bayesian A/B test |
| 22 | Central Limit Theorem | delivery times, standard errors, confidence intervals |
| 23 | Maximum Likelihood | MLE for common models, cross entropy as likelihood |
| 24 | Hypothesis Testing and A/B Tests | z test, permutation test, bootstrap, sample size |
| 25 | Naive Bayes | 🏁 milestone: a spam filter from probabilities |

### Phase 4: Machine Learning from Scratch (Days 26 to 30)

| Day | Topic | Application |
|-----|-------|-------------|
| 26 | Loss Functions | MSE, MAE, Huber, stable softmax, cross entropy |
| 27 | Linear Regression with Gradient Descent | ride fares, mini batch SGD, ridge |
| 28 | Logistic Regression and Optimisers | pass/fail prediction, momentum, Adam |
| 29 | Bias, Variance and Cross Validation | measuring bias and variance, k fold CV |
| 30 | Neural Network from Scratch | 🎓 two layer network on spirals, gradient check, report |

## What comes next

After Day 30 you know what happens inside `model.fit()` and `loss.backward()`. The natural next folder is `05_Machine_Learning_with_Scikit_Learn`, where you will use the library versions of everything you built here.

## Folder notes

* `checker.py`: compares your results with each Day's `expected.json` (no need to edit).
* `pytest.ini`: lets every Day's tests import `checker.py`.
