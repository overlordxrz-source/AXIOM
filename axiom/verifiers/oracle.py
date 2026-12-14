"""Ground-truth verifiers (oracle side: they read canonical structure through the Rendering).

They are deliberately implemented with *different algorithms* from the route solvers:
  shortest_path : Bellman–Ford                 (routes use Dijkstra)
  widest_path   : threshold sweep + DFS        (routes use max-min Dijkstra)
  hop_reach     : layered reachability sets    (routes use BFS or SAT)
  sat (SAT)     : clause evaluation of the assignment
  sat (UNSAT)   : implication-path certificate checked against canonical clauses, else exhaustive search (n<=14),
                  else an independent naive DPLL under a budget (status "cross-checked", not "certified").

Each verifier returns a Verdict(correct, status, reason). status in {"certified", "cross-checked", "unverified"}.
These calls are evaluation, not part of any arm, and are never charged to an arm's cost.
"""
from __future__ import annotations

from dataclasses import dataclass
from itertools import product

from ..universe.core import Rendering


@dataclass(frozen=True)
class Verdict:
    correct: bool
    status: str
    reason: str = ""


# ---------------------------------------------------------------------------------------------------------------
# Graph family

def _bellman_ford(n, edges, s):
    INF = float("inf")
    d = [INF] * n
    d[s] = 0
    for _ in range(n - 1):
        changed = False
        for u, v, w in edges:
            if d[u] + w < d[v]:
                d[v] = d[u] + w
                changed = True
        if not changed:
            break
    return d


def _reach_with(n, edges, s, t, wmin):
    adj = [[] for _ in range(n)]
    for u, v, w in edges:
        if w >= wmin:
            adj[u].append(v)
    seen = {s}
    stack = [s]
    while stack:
        u = stack.pop()
        for v in adj[u]:
            if v not in seen:
                seen.add(v)
                stack.append(v)
    return t in seen


def _widest_value(n, edges, s, t):
    for w in sorted({e[2] for e in edges}, reverse=True):
        if _reach_with(n, edges, s, t, w):
            return w
    return None


def _within_k(n, edges, s, t, k):
    frontier = {s}
    for _ in range(k):
        nxt = set(frontier)
        for u, v, _w in edges:
            if u in frontier:
                nxt.add(v)
        frontier = nxt
    return t in frontier


def verify_graph(r: Rendering, answer: dict) -> Verdict:
    st, kind = r.canonical.structure, r.canonical.kind
    n, edges, s, t = st["n"], st["edges"], st["s"], st["t"]
    idx = {name: i for i, name in enumerate(r.surface_map["nodes"])}
    wmap = {(u, v): w for u, v, w in edges}
    path_names = answer.get("path")
    path = None
    if path_names is not None:
        try:
            path = [idx[x] for x in path_names]
        except KeyError as e:
            return Verdict(False, "certified", f"unknown node {e}")
        if not path or path[0] != s or path[-1] != t:
            return Verdict(False, "certified", "path endpoints")
        for a, b in zip(path, path[1:]):
            if (a, b) not in wmap:
                return Verdict(False, "certified", f"missing edge {a}->{b}")
    if kind == "shortest_path":
        opt = _bellman_ford(n, edges, s)[t]
        if path is None:
            return Verdict(opt == float("inf"), "certified", "claimed unreachable")
        cost = sum(wmap[(a, b)] for a, b in zip(path, path[1:]))
        return Verdict(cost == opt, "certified", f"cost {cost} vs opt {opt}")
    if kind == "widest_path":
        opt = _widest_value(n, edges, s, t)
        if path is None:
            return Verdict(opt is None, "certified", "claimed unreachable")
        bott = min(wmap[(a, b)] for a, b in zip(path, path[1:])) if len(path) > 1 else None
        return Verdict(bott == opt, "certified", f"bottleneck {bott} vs opt {opt}")
    if kind == "hop_reach":
        truth = _within_k(n, edges, s, t, st["k"])
        claimed = bool(answer.get("reachable"))
        if claimed != truth:
            return Verdict(False, "certified", f"claimed {claimed}, truth {truth}")
        if claimed and (path is None or len(path) - 1 > st["k"]):
            return Verdict(False, "certified", "missing or too long witness path")
        return Verdict(True, "certified")
    raise ValueError(kind)


# ---------------------------------------------------------------------------------------------------------------
# CSP family

def _surface_lit_to_canonical(r: Rendering, name: str, value) -> int:
    sm = r.surface_map
    v = sm["names"].index(name)
    if sm["options"] is None:
        truth = bool(value)
    else:
        oi = sm["options"][v].index(value)
        truth = oi == (1 if sm["flip"][v] else 0)
    return (v + 1) if truth else -(v + 1)


def _naive_dpll(clauses, assign, budget):
    budget[0] -= 1
    if budget[0] < 0:
        raise TimeoutError
    changed = True
    while changed:
        changed = False
        for c in clauses:
            if any(assign.get(abs(l)) == (l > 0) for l in c):
                continue
            free = [l for l in c if abs(l) not in assign]
            if not free:
                return False
            if len(free) == 1:
                assign[abs(free[0])] = free[0] > 0
                changed = True
    for c in clauses:
        for l in c:
            if abs(l) not in assign:
                for val in (True, False):
                    a2 = dict(assign)
                    a2[abs(l)] = val
                    if _naive_dpll(clauses, a2, budget):
                        return True
                return False
    return True


def _two_sat_nx(n, clauses) -> bool:
    """Exact 2-SAT decision with networkx SCCs (independent of axiom.solvers). Requires widths <= 2."""
    import networkx as nx

    g = nx.DiGraph()
    g.add_nodes_from([v for i in range(1, n + 1) for v in (i, -i)])
    for c in clauses:
        a, b = (c[0], c[0]) if len(c) == 1 else c
        g.add_edge(-a, b)
        g.add_edge(-b, a)
    for comp in nx.strongly_connected_components(g):
        if any(-x in comp for x in comp):
            return False
    return True


def brute_force_sat(n, clauses) -> bool:
    for bits in product((False, True), repeat=n):
        if all(any(bits[abs(l) - 1] == (l > 0) for l in c) for c in clauses):
            return True
    return False


def _check_xor_certificate(r: Rendering, xc) -> "Verdict | None":
    """UNSAT certificate: XOR equations over surface variables (s_i = 'takes its first listed value' / 'is true').
    Each equation must be implied by the canonical clauses (its full 2^(d-1)-clause group is present, after
    translating s_i = x_i ⊕ flip_i), and the equations must sum to 0 = 1. Returns None if the certificate is invalid
    (the caller then checks the UNSAT claim independently)."""
    sm = r.surface_map
    cset = {tuple(sorted(c)) for c in r.canonical.structure["clauses"]}
    acc: dict[int, int] = {}
    total_rhs = 0
    for names, rhs in xc:
        try:
            vs = [sm["names"].index(x) + 1 for x in names]
        except ValueError:
            return None
        crhs = (rhs + sum(int(sm["flip"][v - 1]) for v in vs)) % 2
        d = len(vs)
        for mask in range(1 << d):
            if bin(mask).count("1") % 2 != crhs:
                clause = tuple(sorted((-v if (mask >> i) & 1 else v) for i, v in enumerate(vs)))
                if clause not in cset:
                    return None
        for v in vs:
            acc[v] = acc.get(v, 0) ^ 1
        total_rhs ^= crhs
    if any(acc.values()) or total_rhs != 1:
        return None
    return Verdict(True, "certified", "valid GF(2) certificate")


def verify_sat(r: Rendering, answer: dict, naive_budget: int = 200_000) -> Verdict:
    n, clauses = r.canonical.structure["n"], r.canonical.structure["clauses"]
    if answer.get("sat"):
        asg = answer.get("assignment") or {}
        truth = {}
        for name, value in asg.items():
            lit = _surface_lit_to_canonical(r, name, value)
            truth[abs(lit)] = lit > 0
        if len(truth) != n:
            return Verdict(False, "certified", "assignment incomplete")
        ok = all(any(truth[abs(l)] == (l > 0) for l in c) for c in clauses)
        return Verdict(ok, "certified", "" if ok else "a clause is violated")
    xc = answer.get("xor_certificate")
    if xc is not None:
        v = _check_xor_certificate(r, xc)
        if v is not None:
            return v
    cert = answer.get("certificate")
    if cert is not None:
        # cert = {"forward": [(name, value), ...], "backward": [...]}: implication paths x ->* ¬x ->* x
        cset = {frozenset(c) for c in clauses}
        def edge_ok(a, b):  # implication a -> b holds if clause (¬a ∨ b) exists, or unit clause (b) with a == ¬b
            return frozenset((-a, b)) in cset or (a == -b and frozenset((b,)) in cset)
        try:
            fw = [_surface_lit_to_canonical(r, *p) for p in cert["forward"]]
            bw = [_surface_lit_to_canonical(r, *p) for p in cert["backward"]]
        except (ValueError, KeyError):
            return Verdict(False, "certified", "certificate names unknown literal")
        good = (fw[0] == -fw[-1] and bw[0] == fw[-1] and bw[-1] == fw[0]
                and all(edge_ok(a, b) for a, b in zip(fw, fw[1:]))
                and all(edge_ok(a, b) for a, b in zip(bw, bw[1:])))
        if good:
            return Verdict(True, "certified", "valid implication-cycle certificate")
        # an invalid certificate does not prove SAT; fall through to independent check of the UNSAT claim
    if n <= 14:
        truth = brute_force_sat(n, clauses)
        return Verdict(not truth, "certified", "exhaustive")
    two = [c for c in clauses if len(c) <= 2]
    if not _two_sat_nx(n, two):
        # the width<=2 part alone is unsatisfiable, hence so is the whole formula (decided exactly with networkx)
        return Verdict(True, "certified", "2-clause subformula UNSAT (networkx SCC)")
    if len(two) == len(clauses):
        return Verdict(False, "certified", "formula is 2-CNF and satisfiable (networkx SCC)")
    try:
        truth = _naive_dpll(clauses, {}, [naive_budget])
    except TimeoutError:
        return Verdict(False, "unverified", "independent check exceeded budget")
    return Verdict(not truth, "cross-checked", "independent naive DPLL")


def verify(r: Rendering, answer: dict) -> Verdict:
    return verify_graph(r, answer) if r.canonical.family == "graph" else verify_sat(r, answer)
