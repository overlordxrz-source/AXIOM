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


# ---------------------------------------------------------------------------------------------------------------
# Tseitin parity formulas (E001b positive control)

def random_cubic_graph(rng: random.Random, V: int, max_tries: int = 1000) -> list[tuple[int, int]]:
    """Simple random 3-regular graph on V (even) vertices by the configuration model with rejection."""
    assert V % 2 == 0 and V >= 4
    for _ in range(max_tries):
        stubs = [v for v in range(V) for _ in range(3)]
        rng.shuffle(stubs)
        edges = [tuple(sorted((stubs[2 * i], stubs[2 * i + 1]))) for i in range(len(stubs) // 2)]
        if all(a != b for a, b in edges) and len(set(edges)) == len(edges):
            return edges
    raise RuntimeError("could not sample a simple cubic graph")


def _connected(V: int, edges) -> bool:
    adj = {v: [] for v in range(V)}
    for a, b in edges:
        adj[a].append(b)
        adj[b].append(a)
    seen, stack = {0}, [0]
    while stack:
        for w in adj[stack.pop()]:
            if w not in seen:
                seen.add(w)
                stack.append(w)
    return len(seen) == V


def xor_clauses(vars_: list[int], rhs: int) -> list[list[int]]:
    """CNF of x_{v1} ⊕ ... ⊕ x_{vd} = rhs: one clause per forbidden assignment (2^(d-1) clauses of width d)."""
    out = []
    d = len(vars_)
    for mask in range(1 << d):
        if bin(mask).count("1") % 2 != rhs:  # assignment with wrong parity is forbidden
            # clause is false exactly at this assignment: literal x if bit=0, ¬x if bit=1
            out.append([(-v if (mask >> i) & 1 else v) for i, v in enumerate(vars_)])
    return out


def generate_tseitin(V: int, seed: int, parity: str, broken: bool = False, broken_mode: str = "delete") -> CanonicalInstance:
    """Tseitin formula on a random connected cubic graph: one variable per edge; at each vertex the XOR of its
    incident edge variables equals the vertex charge. Unsatisfiable iff the total charge is odd (graph connected).
    ``broken``: delete one clause of one vertex's XOR group, so the input is no longer a system of XORs
    (deceptive twin: same look, the parity route must refuse).
    ``broken_mode="flip"`` instead negates one literal of one clause, which keeps the clause count at 4V (the
    "delete" twin always has 3 mod 4 clauses, a surface shortcut a learned selector could exploit; REVIEW_001)."""
    assert parity in ("odd", "even")
    rng = random.Random(seed)
    while True:
        edges = random_cubic_graph(rng, V)
        if _connected(V, edges):
            break
    charge = [rng.randint(0, 1) for _ in range(V)]
    if (sum(charge) % 2 == 1) != (parity == "odd"):
        charge[0] ^= 1
    inc = {v: [] for v in range(V)}
    for j, (a, b) in enumerate(edges):
        inc[a].append(j + 1)
        inc[b].append(j + 1)
    clauses = []
    for v in range(V):
        clauses.extend(xor_clauses(inc[v], charge[v]))
    if broken:
        j = rng.randrange(len(clauses))
        if broken_mode == "delete":
            del clauses[j]
        else:
            clauses[j] = [-clauses[j][0]] + clauses[j][1:]
    rng.shuffle(clauses)
    kind = "tseitin_broken" if broken else f"tseitin_{parity}"
    return CanonicalInstance("csp", "sat", {"n": len(edges), "clauses": clauses}, seed,
                             {"dist": kind, "V": V, "parity": parity, "broken": broken})


# ---------------------------------------------------------------------------------------------------------------
# E003: Tseitin formulas with controlled corruption, and XOR + random remainder

def _tseitin_groups(V: int, rng: random.Random, parity: str):
    while True:
        edges = random_cubic_graph(rng, V)
        if _connected(V, edges):
            break
    charge = [rng.randint(0, 1) for _ in range(V)]
    if (sum(charge) % 2 == 1) != (parity == "odd"):
        charge[0] ^= 1
    inc = {v: [] for v in range(V)}
    for j, (a, b) in enumerate(edges):
        inc[a].append(j + 1)
        inc[b].append(j + 1)
    groups = [xor_clauses(inc[v], charge[v]) for v in range(V)]
    return edges, inc, groups


def generate_tseitin_corrupt(V: int, seed: int, parity: str, mode: str, g: int) -> CanonicalInstance:
    """Tseitin formula with g corrupted vertex groups (distinct vertices), count-preserving:
    mode "flip": negate one literal of one clause of the group (the group keeps 4 clauses: 3 of its parity class,
                 1 of the other; no longer an XOR).
    mode "xswap": replace one clause of group A by a clause on a variable triple that is no vertex's triple: one
                 variable of A and two variables of a vertex B not adjacent to A (random signs). (Amendment A1.)"""
    assert parity in ("odd", "even") and mode in ("flip", "xswap") and 0 <= g <= V
    rng = random.Random(seed)
    edges, inc, groups = _tseitin_groups(V, rng, parity)
    triples = {tuple(sorted(inc[v])) for v in range(V)}
    adj = {v: set() for v in range(V)}
    for a, b in edges:
        adj[a].add(b)
        adj[b].add(a)
    for a in rng.sample(range(V), g):
        j = rng.randrange(len(groups[a]))
        c = groups[a][j]
        if mode == "flip":
            k = rng.randrange(len(c))
            groups[a][j] = [(-l if i == k else l) for i, l in enumerate(c)]
        else:
            for _ in range(1000):
                b = rng.randrange(V)
                if b == a or b in adj[a]:
                    continue
                va = rng.choice(inc[a])
                vb = rng.sample(inc[b], 2)
                key = tuple(sorted([va] + vb))
                if len(set(key)) == 3 and key not in triples:
                    break
            else:
                raise RuntimeError("no cross-group triple found")
            groups[a][j] = [v if rng.random() < 0.5 else -v for v in [va] + vb]
    clauses = [c for grp in groups for c in grp]
    rng.shuffle(clauses)
    return CanonicalInstance("csp", "sat", {"n": len(edges), "clauses": clauses}, seed,
                             {"dist": f"tseitin_{mode}", "V": V, "parity": parity, "g": g})


def generate_xor_remainder(V: int, seed: int, parity: str, r: int) -> CanonicalInstance:
    """Intact Tseitin formula plus r random 3-clauses over its variables (the XOR part stays exact; the remainder is
    genuinely non-linear)."""
    rng = random.Random(seed)
    edges, inc, groups = _tseitin_groups(V, rng, parity)
    n = len(edges)
    clauses = [c for grp in groups for c in grp]
    for _ in range(r):
        clauses.append(random_clause(rng, n, 3))
    rng.shuffle(clauses)
    return CanonicalInstance("csp", "sat", {"n": n, "clauses": clauses}, seed,
                             {"dist": "xor_remainder", "V": V, "parity": parity, "r": r})


# ---------------------------------------------------------------------------------------------------------------
# E003b: hidden XOR structure (UNSAT-preserving corruption) on graphs of controlled difficulty

def ladder_graph(V: int) -> list[tuple[int, int]]:
    """Circular ladder (prism) graph on V (even) vertices: cubic, treewidth <= 4."""
    assert V % 2 == 0 and V >= 6
    L = V // 2
    E = [(i, (i + 1) % L) for i in range(L)] + [(L + i, L + (i + 1) % L) for i in range(L)] + \
        [(i, L + i) for i in range(L)]
    return [tuple(sorted(e)) for e in E]


def rewire_graph(edges, V: int, rho: float, rng: random.Random, max_tries: int = 200000):
    """round(rho*|E|) successful degree-preserving double-edge swaps that keep the graph simple and connected."""
    E = list(edges)
    S = set(E)
    target = int(round(rho * len(E)))
    done = tries = 0
    while done < target and tries < max_tries:
        tries += 1
        i, j = rng.sample(range(len(E)), 2)
        (a, b), (c, d) = E[i], E[j]
        if rng.random() < 0.5:
            c, d = d, c
        n1, n2 = tuple(sorted((a, c))), tuple(sorted((b, d)))
        if a == c or b == d or n1 in S or n2 in S:
            continue
        E2 = E[:]
        E2[i], E2[j] = n1, n2
        if not _connected(V, E2):
            continue
        S -= {E[i], E[j]}
        S |= {n1, n2}
        E = E2
        done += 1
    if done < target:
        raise RuntimeError("rewiring did not reach its target")
    return E


def generate_tseitin_hidden(V: int, seed: int, rho: float, mode: str, g: int, parity: str = "odd"):
    """Tseitin formula on a rewired ladder with g vertex groups whose XOR is hidden but still implied:
    mode "shorten": drop the last literal of one clause of the group (strengthening; the 2-clause subsumes the
                    removed pattern, so the formula still implies the group's XOR; UNSAT is preserved);
    mode "split":   replace one clause (a v b v c) by (a v b v y) and (-y v c), y fresh (equisatisfiable; models
                    projected on the original variables are identical);
    mode "mixed":   ceil(g/2) shorten, floor(g/2) split.
    Returns (n, clauses as DIMACS-style signed ints, meta)."""
    assert mode in ("shorten", "split", "mixed") and 0 <= g <= V
    rng = random.Random(seed)
    edges = rewire_graph(ladder_graph(V), V, rho, rng)
    charge = [rng.randint(0, 1) for _ in range(V)]
    if (sum(charge) % 2 == 1) != (parity == "odd"):
        charge[0] ^= 1
    inc = {v: [] for v in range(V)}
    for j, (a, b) in enumerate(edges):
        inc[a].append(j + 1)
        inc[b].append(j + 1)
    n = len(edges)
    hidden = rng.sample(range(V), g)
    kinds = {}
    for t, v in enumerate(hidden):
        kinds[v] = mode if mode != "mixed" else ("shorten" if t < (g + 1) // 2 else "split")
    clauses = []
    for v in range(V):
        grp = xor_clauses(inc[v], charge[v])
        if v in kinds:
            k = rng.randrange(len(grp))
            c = grp[k]
            if kinds[v] == "shorten":
                grp = grp[:k] + grp[k + 1:] + [c[:-1]]
            else:
                n += 1
                grp = grp[:k] + grp[k + 1:] + [c[:-1] + [n], [-n, c[-1]]]
        clauses.extend(grp)
    rng.shuffle(clauses)
    meta = {"V": V, "rho": rho, "mode": mode, "g": g, "parity": parity, "hidden": sorted(kinds.items()),
            "inc": inc, "charge": charge, "n_orig": len(edges)}
    return n, clauses, meta
