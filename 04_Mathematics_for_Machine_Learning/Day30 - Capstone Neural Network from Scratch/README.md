# Day 30: Capstone, a Neural Network from Scratch 🧠🏆

> **Phase 4: Machine Learning from Scratch (capstone)** · ⏱️ 90 to 120 minutes

## What you will learn

Everything in this course meets here. You build and train a **two layer neural network** using only NumPy:

| Piece of the network | Where you learned it |
|----------------------|----------------------|
| `X @ W + b` layers | Day 04 (matrix products, dense layer) |
| ReLU, softmax, cross entropy | Days 13 and 26 |
| Backpropagation | Days 13 and 18 (chain rule, autograd) |
| Gradient check | Day 12 |
| Gradient descent, learning rate | Days 14 and 28 |
| L2 regularisation | Days 27 and 29 |
| Why the hidden layer is needed | Day 13 stretch goal (a linear model cannot solve XOR) |

The data is three interleaved **spirals**. A linear classifier (softmax regression) cannot separate them; your network with one hidden layer of ReLU units can. At the end, the script writes a short **training report**.

## Concepts

```
X (n, 2) ──► Z1 = X W1 + b1 ──► H = ReLU(Z1) ──► S = H W2 + b2 ──► P = softmax(S) ──► loss
                 (n, h)              (n, h)            (n, 3)           (n, 3)
```

| Backward step | Formula |
|---------------|---------|
| Scores | `dS = (P − Y_onehot) / n` |
| Second layer | `dW2 = Hᵀ dS + reg · W2`, `db2 = sum(dS, axis=0)` |
| Into the hidden layer | `dH = dS W2ᵀ` |
| Through ReLU | `dZ1 = dH * (Z1 > 0)` |
| First layer | `dW1 = Xᵀ dZ1 + reg · W1`, `db1 = sum(dZ1, axis=0)` |
| Loss | `cross entropy + ½ reg (‖W1‖² + ‖W2‖²)` |
| He initialisation | `W ~ Normal(0, √(2 / fan_in))`, biases zero |

## Reading from your library 📚

* **ESL**, Ch. 11 *Neural Networks*, especially Sec. 11.3 and 11.4 (the model and back propagation) and Sec. 11.5 (starting values, overfitting, weight decay).
* **EMAI**, Ch. 4 *Optimization for Neural Networks* (the full training picture).
* Stanford CS231n notes, *Putting it together: minimal neural network case study* (the spiral dataset comes from there).

## Your tasks (in `neural_net.py`)

1. `TwoLayerNet.__init__`: He initialisation with `np.random.default_rng(seed)` (draw `W1` first, then `W2`)
2. `TwoLayerNet.forward(X)`: return `(scores, cache)`
3. `TwoLayerNet.loss_and_grads(X, y, reg)`: return `(loss, grads)` with keys `"W1", "b1", "W2", "b2"`
4. `TwoLayerNet.predict(X)`
5. `train(net, X, y, lr, epochs, reg)`: full batch gradient descent; return the list of losses
6. `gradient_check(net, X, y, reg)`: largest relative error between your gradients and numerical ones over all parameters
7. `softmax_regression(X, y, lr, epochs)`: the linear baseline; return its training accuracy
8. `write_report(path, results)`: a Markdown report (template in the docstring)

## How to check your work

```bash
cd "Day30 - Capstone Neural Network from Scratch"
python -m pytest -v
python neural_net.py        # trains, prints results and writes training_report.md
```

<details>
<summary>💡 Hints</summary>

* Keep `X`, `Z1`, `H` and `P` in the cache; backward needs all of them.
* `gradient_check`: for each parameter array, perturb **a few** entries (all of them is fine for this small net with `h = 10`) with central differences; modify the array in place and put the value back afterwards.
* A relative error around `1e-7` is excellent. With ReLU it can be a little larger: if some `Z1` value sits right next to 0, the tiny nudge `h` crosses the kink where ReLU is not differentiable. Below `1e-5` is a pass.
* If the loss does not fall, check the gradient first. If the check passes but training is slow, try a bigger learning rate.

</details>

## Stretch goals ⭐

1. Plot the decision regions: predict on a 300 × 300 grid and use `plt.contourf`.
2. Replace gradient descent with your Day 28 `Adam`. How many fewer epochs does it need?
3. Add a second hidden layer. Does it help on this data?

## Self-check questions

* Why can the linear baseline never do much better than about one in two on spirals, whatever its training time?
* What happens to the decision regions when `reg` is very large? Very small?
* Which line of your code would PyTorch's `loss.backward()` replace?
