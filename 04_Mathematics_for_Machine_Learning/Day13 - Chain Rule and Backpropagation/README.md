# Day 13: Chain Rule and Backpropagation 🔗

> **Phase 2: Calculus and Optimisation** · ⏱️ 45 to 60 minutes

## What you will learn

A neural network is a long **chain of simple functions**. The **chain rule** says the derivative of a chain is the product of the derivatives of its links: `d/dx f(g(x)) = f'(g(x)) · g'(x)`. **Backpropagation** is just the chain rule applied from the loss backwards, reusing every intermediate value. Today you do it by hand on a small computational graph and then train a single sigmoid neuron to learn the logical OR gate.

## Concepts

```
x ──┐
    (×)── p ──(+)── q ──(²)── f        f = (x·y + z)²
y ──┘          │
z ─────────────┘
backward:  df/dq = 2q,  df/dp = df/dq · 1,  df/dx = df/dp · y,  df/dy = df/dp · x,  df/dz = df/dq · 1
```

| Piece | Formula |
|-------|---------|
| Sigmoid | `σ(z) = 1 / (1 + e^(−z))` |
| Its derivative | `σ'(z) = σ(z)(1 − σ(z))` |
| Neuron | `z = w · x + b`, `a = σ(z)` |
| Loss | `L = (a − y)²` |
| Chain rule | `∂L/∂w = ∂L/∂a · ∂a/∂z · ∂z/∂w = 2(a − y) · a(1 − a) · x` |
| | `∂L/∂b = 2(a − y) · a(1 − a)` |

## Reading from your library 📚

* **ESL**, Sec. 11.4 *Fitting Neural Networks* (the back propagation equations).
* **EMAI**, Ch. 4 *Optimization for Neural Networks* (the backpropagation section).
* 3Blue1Brown, *Neural Networks*, chapter 4 *Backpropagation calculus*.

## Your tasks (in `chain_rule.py`)

1. `sigmoid(z)` and 2. `sigmoid_derivative(z)`
3. `chain_derivative(f_prime, g, g_prime, x)`
4. `graph_forward_backward(x, y, z)`: return `(f, {"x": ..., "y": ..., "z": ...})`
5. `neuron_forward(x, w, b)`: return `(z, a)`
6. `neuron_backward(x, w, b, y)`: return `(loss, dw, db)`
7. `train_neuron(X, Y, lr, epochs)`: batch gradient descent with the **average** gradient; start from zeros

## How to check your work

```bash
cd "Day13 - Chain Rule and Backpropagation"
python -m pytest -v
python chain_rule.py
```

<details>
<summary>💡 Hints</summary>

* Do the forward pass first and keep every intermediate (`p`, `q`, `z`, `a`): the backward pass needs them.
* `train_neuron`: inside each epoch, loop over the 4 examples, add up `dw` and `db`, divide by 4, then update.

</details>

## Stretch goals ⭐

1. Try to learn XOR (`Y = [0, 1, 1, 0]`) with one neuron. Why does it fail? (Day 30 fixes it with a hidden layer.)
2. Replace the squared loss with binary cross entropy and redo the derivative. The `a(1 − a)` factor cancels!

## Self-check questions

* Why is the backward pass about as cheap as the forward pass?
* Where is `σ'(z)` close to zero, and why does that slow learning ("vanishing gradients")?
