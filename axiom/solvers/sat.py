"""SAT solvers used by routes (charged to a Ledger).

Literal codes: variable i (0-based) has positive literal 2*i and negative literal 2*i + 1; negation is ``l ^ 1``.

* ``dpll``          generic DPLL: two-watched-literal unit propagation, static most-occurrences branching,
                    True-first phase, chronological backtracking, **no clause learning**. This is the "direct"
                    generic constraint solver. Op counts: one per assignment, one per watched clause visited,
                    one per literal scanned for a replacement watch, one per variable scanned for branching.
* ``two_sat_scc``   Aspvall–Plass–Tarjan style: implication graph + strongly connected components (iterative
                    Kosaraju). Only valid for clauses of width <= 2. Encode ops: one per implication edge written.
                    Solve ops: one per vertex visit and per edge traversal (both passes).
"""
from __future__ import annotations

from collections import deque

from ..costs import Ledger


def lit_code(i: int, positive: bool) -> int:
    return 2 * i + (0 if positive else 1)


def dpll(n: int, clauses: list[list[int]], led: Ledger) -> tuple[bool, list[bool] | None]:
    cls = [list(dict.fromkeys(c)) for c in clauses]  # drop duplicate literals
    W: list[list[int]] = [[] for _ in range(2 * n)]
    val = [-1] * n
    trail: list[int] = []
    units: list[int] = []
    occ = [0] * n
    for ci, c in enumerate(cls):
        led.tick(len(c) + len(c) * len(c))  # read + O(w^2) tautology scan (scan charged since REVIEW_001)
        if not c:
            return False, None
        if any((l ^ 1) in c for l in c):  # tautology: always satisfied, never watched
            continue
        for l in c:
            occ[l >> 1] += 1
        if len(c) == 1:
            units.append(c[0])
        else:
            W[c[0]].append(ci)
            W[c[1]].append(ci)
    order = sorted(range(n), key=lambda v: -occ[v])
    led.tick(max(1, n * max(1, n.bit_length())))  # branching-order sort (charged since REVIEW_001)
    pos_in_order = {v: k for k, v in enumerate(order)}

    def value(l: int) -> int:
        v = val[l >> 1]
        return -1 if v < 0 else v ^ (l & 1)

    def assign(l: int) -> None:
        val[l >> 1] = 1 ^ (l & 1)
        trail.append(l)
        led.tick()

    qhead = 0

    def propagate() -> bool:
        nonlocal qhead
        while qhead < len(trail):
            fl = trail[qhead] ^ 1  # this literal just became false
            qhead += 1
            ws = W[fl]
            keep: list[int] = []
            idx = 0
            while idx < len(ws):
                ci = ws[idx]
                idx += 1
                led.tick()
                c = cls[ci]
                if c[0] == fl:
                    c[0], c[1] = c[1], c[0]
                if value(c[0]) == 1:
                    keep.append(ci)
                    continue
                moved = False
                for k in range(2, len(c)):
                    led.tick()
                    if value(c[k]) != 0:
                        c[1], c[k] = c[k], c[1]
                        W[c[1]].append(ci)
                        moved = True
                        break
                if moved:
                    continue
                keep.append(ci)
                if value(c[0]) == 0:  # conflict
                    keep.extend(ws[idx:])
                    W[fl] = keep
                    return False
                assign(c[0])
            W[fl] = keep
        return True

    for u in units:
        vu = value(u)
        if vu == 0:
            return False, None
        if vu < 0:
            assign(u)
    if not propagate():
        return False, None

    stack: list[tuple[int, int, bool, int]] = []  # (trail_len_before, decision literal, flipped?, order position)
    ptr = 0
    while True:
        while ptr < n and val[order[ptr]] >= 0:
            led.tick()
            ptr += 1
        if ptr == n:
            return True, [v == 1 for v in val]
        var = order[ptr]
        stack.append((len(trail), lit_code(var, True), False, ptr))
        assign(lit_code(var, True))
        ok = propagate()
        while not ok:
            # chronological backtracking
            while stack and stack[-1][2]:
                stack.pop()
                led.tick()
            if not stack:
                return False, None
            tl, dl, _, p = stack.pop()
            for l in trail[tl:]:
                val[l >> 1] = -1
                led.tick()  # backtrack undo (charged since REVIEW_001)
            del trail[tl:]
            qhead = tl
            ptr = min(ptr, p)
            stack.append((tl, dl ^ 1, True, p))
            assign(dl ^ 1)
            ok = propagate()


def implication_graph(n: int, clauses: list[list[int]], led: Ledger) -> list[list[int]]:
    """Clause (a ∨ b) -> edges ¬a→b and ¬b→a; unit (a) -> ¬a→a. Requires width <= 2."""
    adj: list[list[int]] = [[] for _ in range(2 * n)]
    for c in clauses:
        if len(c) == 1:
            a = c[0]
            adj[a ^ 1].append(a)
            led.tick()
        elif len(c) == 2:
            a, b = c
            adj[a ^ 1].append(b)
            adj[b ^ 1].append(a)
            led.tick(2)
        else:
            raise ValueError("clause width > 2")
    return adj


def scc_kosaraju(adj: list[list[int]], led: Ledger) -> list[int]:
    """Component id per vertex; ids are in topological order of the condensation (sources first)."""
    N = len(adj)
    radj: list[list[int]] = [[] for _ in range(N)]
    for u in range(N):
        for v in adj[u]:
            radj[v].append(u)
            led.tick()
    seen = [False] * N
    order: list[int] = []
    for s in range(N):
        if seen[s]:
            continue
        seen[s] = True
        stack = [(s, 0)]
        while stack:
            u, i = stack[-1]
            led.tick()
            if i < len(adj[u]):
                stack[-1] = (u, i + 1)
                v = adj[u][i]
                if not seen[v]:
                    seen[v] = True
                    stack.append((v, 0))
            else:
                stack.pop()
                order.append(u)
    comp = [-1] * N
    c = 0
    for s in reversed(order):
        if comp[s] >= 0:
            continue
        comp[s] = c
        stack2 = [s]
        while stack2:
            u = stack2.pop()
            led.tick()
            for v in radj[u]:
                led.tick()
                if comp[v] < 0:
                    comp[v] = c
                    stack2.append(v)
        c += 1
    return comp


def _path(adj: list[list[int]], a: int, b: int, led: Ledger) -> list[int]:
    prev = {a: None}
    q = deque([a])
    while q and b not in prev:
        u = q.popleft()
        led.tick()
        for v in adj[u]:
            led.tick()
            if v not in prev:
                prev[v] = u
                q.append(v)
    if b not in prev:
        raise RuntimeError("no path; SCC result inconsistent")
    out = [b]
    while out[-1] != a:
        out.append(prev[out[-1]])
    return out[::-1]


def two_sat_scc(n: int, clauses: list[list[int]], led: Ledger, stage_names=("encode", "solve", "decode")):
    """Returns (sat, assignment | None, certificate | None).
    UNSAT certificate: (var, path x→¬x, path ¬x→x) as literal-code lists over the implication graph."""
    enc, sol, dec = stage_names
    with led.stage(enc):
        adj = implication_graph(n, clauses, led)
    with led.stage(sol):
        comp = scc_kosaraju(adj, led)
        bad = next((i for i in range(n) if comp[2 * i] == comp[2 * i + 1]), None)
        led.tick(n)
    with led.stage(dec):
        if bad is not None:
            x, nx = 2 * bad, 2 * bad + 1
            return False, None, (bad, _path(adj, x, nx, led), _path(adj, nx, x, led))
        return True, [comp[2 * i] > comp[2 * i + 1] for i in range(n)], None
