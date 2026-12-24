"""Finite graph search for a monotone Rayleigh quotient.

Run with uv run --with numpy python slow/rayleigh.py, followed by the
number of vertices, the circular quadrature size and the number of graphs.
"""

from itertools import combinations
from sys import argv

import numpy as np


def coordinates(n, m):
    index = np.arange(m ** (n - 1))
    modes = np.arange(n)
    angles = (index[:, None] // (m**modes)) % m
    return np.exp((2j * np.pi / m) * angles)


def moments(z, edges, coupling):
    n = z.shape[1]
    energy = edges @ coupling
    weight = np.exp(energy - energy.max())
    weight /= weight.sum()
    g = np.real((weight * z.T) @ z.conj())
    u = np.real((weight * (z**2).T) @ (z[:, :, None] * z[:, None, :]).reshape(len(z), -1).conj())
    return g, u.reshape(n, n, n)


def search(n, m, count, seed=183, batch=160):
    rng = np.random.default_rng(seed)
    z = coordinates(n, m)
    edge = np.stack([np.real(z[:, i] * z[:, j].conj()) for i, j in combinations(range(n), 2)], axis=1)
    least = 1.
    for repetition in range(count):
        coupling = 10 ** rng.uniform(-1.4, .55, edge.shape[1])
        g, u = moments(z, edge, coupling)
        w = np.exp(rng.uniform(-9, 2, size=(batch, n)))
        w = np.vstack([w, np.eye(n)])
        w /= np.sum(w, axis=1, keepdims=True)
        p = w @ g
        var = np.sum(w * p, axis=1)
        h = np.einsum('ijk,tk->tij', u, w)
        a = np.einsum('tij,tj->ti', h, w)
        b = h / (a[:, :, None] * p[:, None, :])
        q = (b + b.transpose(0, 2, 1)) * (.5 * var[:, None, None])
        y = 1 / q.diagonal(axis1=1, axis2=2)
        y /= y.sum(1, keepdims=True)
        for _ in range(22):
            qy = np.einsum('tij,tj->ti', q, y)
            y /= qy
            y /= y.sum(1, keepdims=True)
        rate = np.einsum('tij,ti,tj->t', q, y, y)
        k = np.argmin(rate)
        if rate[k] < least - 1e-6:
            least = rate[k]
            print(repetition, least, coupling, w[k], y[k], q[k], flush=True)
        if least < .995:
            break
    print("minimum", least)


if __name__ == "__main__":
    search(*map(int, argv[1:]))
