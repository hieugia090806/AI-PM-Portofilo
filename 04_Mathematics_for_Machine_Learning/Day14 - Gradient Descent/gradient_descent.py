"""Day 14: Gradient descent, learning rates, Rosenbrock and placing a delivery hub.

Fill in every TODO, then run: python -m pytest -v
"""
import numpy as np

DISTRICTS = ["District 1", "Binh Thanh", "Thu Duc", "District 7", "Tan Binh"]
POINTS = np.array([[0.0, 0.0], [1.5, 1.2], [6.0, 3.5], [1.0, -4.0], [-3.0, 2.5]])   # km from Ben Thanh
ORDERS = np.array([120, 80, 150, 90, 60], dtype=float)                               # orders per day


def gradient_descent(grad, x0, lr=0.1, steps=1000, tol=1e-8):
    """Run x <- x - lr * grad(x). Stop early when ‖grad(x)‖ < tol.
    Return (x, history) where history is an array whose first row is x0 and each next row is a new x."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def has_diverged(history):
    """True if history contains nan/inf or its last point has norm above 1e6."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def best_learning_rate(f, grad, x0, lrs, steps=200):
    """The learning rate (from lrs) whose run ends at the lowest f; diverged runs count as inf."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def rosenbrock(p):
    """(1 - x)² + 100 (y - x²)²"""
    # TODO
    raise NotImplementedError("TODO: implement this")


def rosenbrock_grad(p):
    """Gradient of rosenbrock as an array [df/dx, df/dy]."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def hub_cost(h, points, weights):
    """Σ w_i ‖h - p_i‖² (float)."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def hub_grad(h, points, weights):
    """Gradient of hub_cost: 2 Σ w_i (h - p_i)."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def best_hub(points, weights, lr=0.001, steps=5000):
    """Hub location found by gradient_descent from the origin."""
    # TODO
    raise NotImplementedError("TODO: implement this")


if __name__ == "__main__":
    f = lambda x: float(x @ x)
    g = lambda x: 2 * x
    for lr in (0.01, 0.1, 0.5, 0.9, 1.1):
        x, hist = gradient_descent(g, [3.0, -2.0], lr, 100)
        print(f"lr={lr:<4} diverged={has_diverged(hist)!s:5} final f={f(x):.2e}")
    x, hist = gradient_descent(rosenbrock_grad, [-1.5, 2.0], lr=0.001, steps=20000)
    print("rosenbrock end:", x.round(4), "after", len(hist) - 1, "steps")
    print("hub (km from Ben Thanh):", best_hub(POINTS, ORDERS).round(3))
