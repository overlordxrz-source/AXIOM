"""A small CART regression tree (numpy only). Deterministic: ties go to the lowest feature index, then the lowest
threshold. Hyperparameters are frozen in the E002 preregistration (max_depth 4, min_leaf 8).

``fit`` counts its own work in ``self.train_ops`` (one op per candidate split evaluated plus one per sorted item,
charged n log n per feature per node), which E002 reports as part of the discovery cost.
``predict`` charges one op per node visited to the ledger passed in.
"""
from __future__ import annotations

import math

import numpy as np


class RegressionTree:
    def __init__(self, max_depth: int = 4, min_leaf: int = 8):
        self.max_depth, self.min_leaf = max_depth, min_leaf
        self.root = None
        self.train_ops = 0

    def fit(self, X, y) -> "RegressionTree":
        X, y = np.asarray(X, float), np.asarray(y, float)
        self.root = self._grow(X, y, 0)
        return self

    def _grow(self, X, y, depth):
        n = len(y)
        leaf = ("leaf", float(y.mean()))
        if depth >= self.max_depth or n < 2 * self.min_leaf:
            return leaf
        base = float(((y - y.mean()) ** 2).sum())
        best = None  # (sse, feat, thr)
        for j in range(X.shape[1]):
            order = np.argsort(X[:, j], kind="stable")
            xs, ys = X[order, j], y[order]
            self.train_ops += int(n * max(1, math.ceil(math.log2(n))))
            cs, cs2 = np.cumsum(ys), np.cumsum(ys * ys)
            tot, tot2 = cs[-1], cs2[-1]
            for k in range(self.min_leaf, n - self.min_leaf + 1):
                self.train_ops += 1
                if xs[k - 1] == xs[k]:
                    continue
                l_n, r_n = k, n - k
                l_s, r_s = cs[k - 1], tot - cs[k - 1]
                sse = (cs2[k - 1] - l_s * l_s / l_n) + ((tot2 - cs2[k - 1]) - r_s * r_s / r_n)
                if best is None or sse < best[0] - 1e-12:
                    best = (sse, j, (xs[k - 1] + xs[k]) / 2.0)
        if best is None or best[0] >= base - 1e-12:
            return leaf
        _, j, thr = best
        mask = X[:, j] <= thr
        return ("split", j, float(thr), self._grow(X[mask], y[mask], depth + 1),
                self._grow(X[~mask], y[~mask], depth + 1))

    def predict_one(self, x, led=None) -> float:
        node = self.root
        while node[0] == "split":
            if led is not None:
                led.tick()
            node = node[3] if x[node[1]] <= node[2] else node[4]
        if led is not None:
            led.tick()
        return node[1]

    def describe(self, names, node=None, depth=0) -> list[str]:
        node = self.root if node is None else node
        pad = "  " * depth
        if node[0] == "leaf":
            return [f"{pad}-> {node[1]:.3f}"]
        out = [f"{pad}{names[node[1]]} <= {node[2]:.4g}"]
        out += self.describe(names, node[3], depth + 1)
        out.append(f"{pad}{names[node[1]]} > {node[2]:.4g}")
        out += self.describe(names, node[4], depth + 1)
        return out
