# Day 18: Mini Autograd Milestone 🏁

> **Phase 2: Calculus and Optimisation (milestone)** · ⏱️ 60 to 90 minutes

## What you will learn

PyTorch's `loss.backward()` is not magic: it is the chain rule (Day 13) applied automatically over a graph of operations. Today you build your own tiny **automatic differentiation engine**, in the spirit of Andrej Karpathy's *micrograd*. Every number becomes a `Value` that remembers how it was made; calling `backward()` walks the graph in reverse **topological order** and fills in every `.grad`. Then you use it to fit a line with gradient descent, exactly like a real training loop.

## Concepts

| Operation `out = ...` | Local rule added during backward |
|-----------------------|----------------------------------|
| `a + b` | `a.grad += out.grad`, `b.grad += out.grad` |
| `a * b` | `a.grad += b.data · out.grad`, `b.grad += a.data · out.grad` |
| `a ** k` (k a number) | `a.grad += k · a.data^(k−1) · out.grad` |
| `a.exp()` | `a.grad += out.data · out.grad` |
| `a.tanh()` | `a.grad += (1 − out.data²) · out.grad` |
| `a.relu()` | `a.grad += (out.data > 0) · out.grad` |

* Use `+=` (not `=`) because a value can be used several times (`x * x`).
* `backward()`: build a topological order of all nodes, set `self.grad = 1`, then call each node's `_backward` from the end.
* Subtraction, negation and division are built from the rules above: `a − b = a + (−1 · b)`, `a / b = a · b⁻¹`.

## Reading from your library 📚

* **ESL**, Sec. 11.4 *Fitting Neural Networks* (back propagation as a two pass algorithm).
* **EMAI**, Ch. 4 *Optimization for Neural Networks* (automatic differentiation and computational graphs).
* Andrej Karpathy, *The spelled out intro to neural networks and backpropagation: building micrograd* (YouTube).

## Your tasks (in `autograd.py`)

1. `Value.__add__`, `Value.__mul__`, `Value.__pow__`
2. `Value.exp`, `Value.tanh`, `Value.relu`
3. `Value.backward`
4. `neuron(xs, ws, b)`: `tanh(Σ wᵢ xᵢ + b)` built from `Value`s
5. `fit_line(xs, ys, lr, epochs)`: fit `y = w x + b` by minimising the mean squared error with your engine; return `(w, b)` as floats

The other operators (`-`, `/`, `radd`, ...) are already written on top of yours.

## How to check your work

```bash
cd "Day18 - Mini Autograd Milestone"
python -m pytest -v
python autograd.py
```

<details>
<summary>💡 Hints</summary>

* Inside `__add__`: `other = other if isinstance(other, Value) else Value(other)`, then create `out` and define `def _backward(): ...`, then `out._backward = _backward`.
* Topological order: a recursive `build(v)` that visits children first and appends `v` after them, with a `visited` set.
* `fit_line`: every epoch make fresh `Value(w)`, `Value(b)`, build the loss, call `backward()`, then update the floats with their `.grad`.

</details>

## Stretch goals ⭐

1. Add `log()` and `sigmoid()` and train a logistic regression with your engine.
2. If PyTorch is installed, compare your gradients with `torch.tensor(..., requires_grad=True)`.

## Self-check questions

* What goes wrong if `backward()` visits a node before all nodes that use it?
* Why must gradients be reset to zero before each new backward pass?
