"""
Training a small neural network by hand: backpropagation, a gradient check, and SGD vs Adam.
============================================================================================

Continuous Optimization (MasterMath) -- Lecture 14 demo.

We fit a feed-forward network  h_x(w) = W^3 tanh(W^2 tanh(W^1 w + b^1) + b^2) + b^3
to noisy samples of a 1-D function, using only numpy.

  1. Reverse-mode AD (backpropagation) is written out by hand, layer by layer:
         delta^L = dLoss/dz^L,   delta^l = (W^{l+1}^T delta^{l+1}) * sigma'(z^l),
         dW^l = delta^l a^{l-1}^T,   db^l = delta^l.
  2. A gradient check compares the exact directional derivative <grad f, d> from
     backprop with the finite difference (f(x + h d) - f(x)) / h.  The error behaves
     like  O(h) + O(eps/h): at best about sqrt(eps) ~ 1e-8, whereas AD is exact.
  3. We train with mini-batch SGD, SGD with momentum and Adam, and compare the
     training loss curves.

Run locally with:  pip install numpy matplotlib  &&  python mlp_training.py
"""

import numpy as np
import matplotlib.pyplot as plt

# ----------------------------------------------------------------------------------
# Data: T noisy samples of a smooth 1-D function
# ----------------------------------------------------------------------------------
rng = np.random.default_rng(0)
T = 200
w_data = np.sort(rng.uniform(-np.pi, np.pi, T))[None, :]          # inputs,  shape (1, T)
y_data = np.sin(2 * w_data) + 0.3 * w_data + 0.1 * rng.standard_normal((1, T))

# ----------------------------------------------------------------------------------
# Network: layer widths d_0 = 1, d_1 = d_2 = 32, d_3 = 1, tanh activations
# ----------------------------------------------------------------------------------
WIDTHS = [1, 32, 32, 1]


def init_params(seed=1):
    """Random initialisation with Var(W_ij) = 1/d_{l-1} (keeps activations of order one)."""
    r = np.random.default_rng(seed)
    return [(r.standard_normal((WIDTHS[l], WIDTHS[l - 1])) / np.sqrt(WIDTHS[l - 1]),
             np.zeros((WIDTHS[l], 1)))
            for l in range(1, len(WIDTHS))]


def forward(params, w):
    """Forward pass. Returns the output and the cache of all intermediates (needed by backprop)."""
    a = w
    cache = [(None, a)]
    for l, (W, b) in enumerate(params, start=1):
        z = W @ a + b
        a = z if l == len(params) else np.tanh(z)                     # linear output layer
        cache.append((z, a))
    return a, cache


def loss(params, w=w_data, y=y_data):
    """Mean squared error  f(x) = 1/(2T) sum_i ||h_x(w_i) - y_i||^2."""
    out, _ = forward(params, w)
    return 0.5 * np.mean(np.sum((out - y) ** 2, axis=0))


def backward(params, w=w_data, y=y_data):
    """Reverse-mode AD (backpropagation): returns the gradient of the loss, layer by layer."""
    out, cache = forward(params, w)
    n = w.shape[1]
    delta = (out - y) / n                                             # dLoss/dz^L (linear output)
    grads = [None] * len(params)
    for l in range(len(params), 0, -1):
        W, _ = params[l - 1]
        a_prev = cache[l - 1][1]
        grads[l - 1] = (delta @ a_prev.T, delta.sum(axis=1, keepdims=True))
        if l > 1:
            z_prev = cache[l - 1][0]
            delta = (W.T @ delta) * (1 - np.tanh(z_prev) ** 2)        # chain rule through tanh
    return grads


# Helpers to treat all parameters as one vector x in R^n
def flatten(params):
    return np.concatenate([np.concatenate([W.ravel(), b.ravel()]) for W, b in params])


def unflatten(x):
    params, k = [], 0
    for l in range(1, len(WIDTHS)):
        m, n = WIDTHS[l], WIDTHS[l - 1]
        W = x[k:k + m * n].reshape(m, n); k += m * n
        b = x[k:k + m].reshape(m, 1); k += m
        params.append((W, b))
    return params


# ----------------------------------------------------------------------------------
# 1. Gradient check: backprop (exact) versus finite differences
# ----------------------------------------------------------------------------------
def gradient_check(seed=2):
    x = flatten(init_params())
    d = np.random.default_rng(seed).standard_normal(x.size)
    d /= np.linalg.norm(d)
    exact = flatten(backward(unflatten(x))) @ d                       # <grad f(x), d> by AD
    hs = 10.0 ** -np.arange(1, 15)
    f0 = loss(unflatten(x))
    fd = np.array([(loss(unflatten(x + h * d)) - f0) / h for h in hs])
    err = np.abs(fd - exact) / abs(exact)

    plt.figure(figsize=(6, 4))
    plt.loglog(hs, err, "o-")
    plt.gca().invert_xaxis()
    plt.xlabel("finite-difference step $h$")
    plt.ylabel("relative error vs. backprop")
    plt.title("Finite differences: truncation $O(h)$ vs round-off $O(\\varepsilon/h)$")
    plt.grid(True, which="both", alpha=0.3)
    plt.show()
    print(f"directional derivative by backprop : {exact:.15f}")
    print(f"best finite difference (h = {hs[err.argmin()]:.0e}) has relative error {err.min():.1e}")
    print(f"number of parameters n = {x.size}; a full finite-difference gradient needs n+1 = {x.size + 1} loss evaluations")


# ----------------------------------------------------------------------------------
# 2. Training: mini-batch SGD, momentum and Adam
# ----------------------------------------------------------------------------------
def train(method="adam", h=1e-2, epochs=300, batch=20, beta1=0.9, beta2=0.999, eps=1e-8, seed=3):
    r = np.random.default_rng(seed)
    x = flatten(init_params())
    m = np.zeros_like(x)
    v = np.zeros_like(x)
    history, k = [loss(unflatten(x))], 0
    for _ in range(epochs):
        for idx in np.array_split(r.permutation(T), T // batch):
            g = flatten(backward(unflatten(x), w_data[:, idx], y_data[:, idx]))   # stochastic gradient
            if method == "sgd":
                x -= h * g
            elif method == "momentum":
                m = beta1 * m + (1 - beta1) * g
                x -= h * m
            elif method == "adam":
                m = beta1 * m + (1 - beta1) * g
                v = beta2 * v + (1 - beta2) * g ** 2
                m_hat = m / (1 - beta1 ** (k + 1))
                v_hat = v / (1 - beta2 ** (k + 1))
                x -= h * m_hat / (np.sqrt(v_hat) + eps)
            k += 1
        history.append(loss(unflatten(x)))
    return x, np.array(history)


def compare(h_sgd=0.1, h_adam=0.01, epochs=300):
    runs = {"SGD": train("sgd", h_sgd, epochs),
            "momentum": train("momentum", h_sgd, epochs),
            "Adam": train("adam", h_adam, epochs)}

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11, 4))
    for name, (x, hist) in runs.items():
        ax1.semilogy(hist, label=name)
    ax1.set_xlabel("epoch")
    ax1.set_ylabel("training loss")
    ax1.set_title("Training loss")
    ax1.legend()
    ax1.grid(True, which="both", alpha=0.3)

    grid = np.linspace(-np.pi, np.pi, 400)[None, :]
    ax2.plot(w_data.ravel(), y_data.ravel(), ".", color="gray", alpha=0.6, label="data")
    for name, (x, _) in runs.items():
        ax2.plot(grid.ravel(), forward(unflatten(x), grid)[0].ravel(), label=name)
    ax2.set_xlabel("$\\omega$")
    ax2.set_title("Fitted network $h_x(\\omega)$")
    ax2.legend()
    plt.tight_layout()
    plt.show()
    for name, (_, hist) in runs.items():
        print(f"{name:9s} final training loss {hist[-1]:.2e}")


if __name__ == "__main__":
    gradient_check()
    compare()
