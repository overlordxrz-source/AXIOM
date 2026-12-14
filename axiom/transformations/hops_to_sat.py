"""Translation of k-hop reachability into SAT (the designed *harmful* route, negative control).

Variables x[v][i] for surface node v and step i in 0..k: "a walk that starts at s is at v after i steps".
Clauses:
  x[s][0];  ¬x[v][0] for v != s;  x[t][k];
  for i >= 1 and every v:  ¬x[v][i] ∨ x[v][i-1] ∨ OR_{(u,v) in E} x[u][i-1]     (stay or arrive along an edge)
A model yields a walk of <= k edges (trace back from t; drop stays). Conversely, any s-t path of <= k edges gives a
model (follow the path, then stay at t). So the formula is satisfiable iff t is reachable from s within k hops.
Size: (k+1)·n variables, about k·(n + m) + n literals in the step clauses — already Θ(k) times the BFS input
before any search.
"""
from __future__ import annotations

from ..costs import Ledger
from ..solvers.sat import lit_code


def encode(n: int, adj_in: list[list[int]], s: int, t: int, k: int, led: Ledger):
    var = lambda v, i: i * n + v  # noqa: E731
    clauses: list[list[int]] = [[lit_code(var(s, 0), True)], [lit_code(var(t, k), True)]]
    for v in range(n):
        if v != s:
            clauses.append([lit_code(var(v, 0), False)])
    led.tick(n + 1)
    for i in range(1, k + 1):
        for v in range(n):
            c = [lit_code(var(v, i), False), lit_code(var(v, i - 1), True)]
            c.extend(lit_code(var(u, i - 1), True) for u in adj_in[v])
            led.tick(len(c))
            clauses.append(c)
    return (k + 1) * n, clauses


def decode(n: int, adj_in: list[list[int]], s: int, t: int, k: int, model: list[bool], led: Ledger) -> list[int]:
    var = lambda v, i: i * n + v  # noqa: E731
    walk = [t]
    v = t
    for i in range(k, 0, -1):
        led.tick()
        if model[var(v, i - 1)]:
            continue  # stayed
        for u in adj_in[v]:
            led.tick()
            if model[var(u, i - 1)]:
                v = u
                walk.append(v)
                break
        else:
            raise RuntimeError("model violates step clause")
    if v != s:
        raise RuntimeError("walk does not start at s")
    return walk[::-1]
