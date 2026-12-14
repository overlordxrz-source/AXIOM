"""Constraint-satisfaction family generator.

Canonical structure: {"n": int, "clauses": [[lit, ...], ...]} with variables 1..n and literal = +v / -v
(DIMACS convention). Kind "sat": find a satisfying assignment or report UNSAT.

Distributions:
  two_sat  : every clause has exactly 2 distinct variables          (2-SAT; polynomial)
  mixed    : a fraction q3 of clauses have 3 variables, rest have 2 (deceptive twin: same look, not 2-SAT)
  three_sat: every clause has 3 variables
"""
from __future__ import annotations

import random

from .core import CanonicalInstance

DISTS = ("two_sat", "mixed", "three_sat")


def random_clause(rng: random.Random, n: int, width: int) -> list[int]:
    vs = rng.sample(range(1, n + 1), width)
    return [v if rng.random() < 0.5 else -v for v in vs]


def generate(dist: str, n: int, seed: int, alpha: float = 1.0, q3: float = 0.1) -> CanonicalInstance:
    assert dist in DISTS, dist
    rng = random.Random(seed)
    m = max(1, int(round(alpha * n)))
    clauses = []
    for _ in range(m):
        if dist == "two_sat":
            w = 2
        elif dist == "three_sat":
            w = 3
        else:
            w = 3 if rng.random() < q3 else 2
        clauses.append(random_clause(rng, n, min(w, n)))
    if dist == "mixed" and all(len(c) == 2 for c in clauses) and n >= 3:
        clauses[0] = random_clause(rng, n, 3)  # guarantee the deceptive property
    return CanonicalInstance("csp", "sat", {"n": n, "clauses": clauses}, seed,
                             {"dist": dist, "n": n, "alpha": alpha, "q3": q3 if dist == "mixed" else None})
