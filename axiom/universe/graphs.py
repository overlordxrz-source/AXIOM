"""Graph-traversal family generator.

Canonical structure: {"n": int, "edges": [[u, v, w], ...], "s": int, "t": int, ...}
Nodes are 0..n-1. Directed edges, no self-loops, no parallel edges, integer weights in [1, wmax].
Kinds:
  shortest_path : minimise total weight of an s->t path
  widest_path   : maximise the minimum edge weight (capacity) along an s->t path   (deceptive twin)
  hop_reach     : is there an s->t path with at most k edges?  (structure["k"])
"""
from __future__ import annotations

import random
from collections import deque

from .core import CanonicalInstance

KINDS = ("shortest_path", "widest_path", "hop_reach")


def random_digraph(rng: random.Random, n: int, out_deg: float, wmax: int = 9) -> list[list[int]]:
    m_target = int(round(out_deg * n))
    m_target = min(m_target, n * (n - 1))
    edges: set[tuple[int, int]] = set()
    while len(edges) < m_target:
        u, v = rng.randrange(n), rng.randrange(n)
        if u != v:
            edges.add((u, v))
    return [[u, v, rng.randint(1, wmax)] for (u, v) in sorted(edges)]


def _hop_dist(n: int, edges: list[list[int]], s: int, t: int) -> int | None:
    adj: list[list[int]] = [[] for _ in range(n)]
    for u, v, _ in edges:
        adj[u].append(v)
    dist = [-1] * n
    dist[s] = 0
    q = deque([s])
    while q:
        u = q.popleft()
        for v in adj[u]:
            if dist[v] < 0:
                dist[v] = dist[u] + 1
                q.append(v)
    return None if dist[t] < 0 else dist[t]


def generate(kind: str, n: int, seed: int, out_deg: float = 3.0, wmax: int = 9) -> CanonicalInstance:
    assert kind in KINDS, kind
    rng = random.Random(seed)
    edges = random_digraph(rng, n, out_deg, wmax)
    s = rng.randrange(n)
    t = rng.randrange(n - 1)
    t = t if t < s else t + 1
    structure: dict = {"n": n, "edges": edges, "s": s, "t": t}
    if kind == "hop_reach":
        d = _hop_dist(n, edges, s, t)
        if d is None:
            k = rng.randint(1, max(1, n // 4))
        elif d >= 2 and rng.random() < 0.5:
            k = d - 1  # NO instance: reachable, but not within k
        else:
            k = d      # YES instance, tight
        structure["k"] = k
    return CanonicalInstance("graph", kind, structure, seed, {"n": n, "out_deg": out_deg, "wmax": wmax})
