"""Surface-only features for route selection (E002). Feature list frozen in experiments/registry.json (E002).

Features are computed from the *parsed surface object* (SurfaceCNF / SurfaceGraph), which every route builds anyway
(the parse is shared). Every item touched is charged to the ledger's current stage (the caller uses "recognise").
Nothing here may read canonical data (checked by tests/test_leakage.py).

CSP generic (12): log2 n, log2 m, m/n, width fractions (1, 2, 3, >=4), max width, mean variable occurrence,
    coefficient of variation of occurrence, fraction of negative literals, mean per-variable polarity imbalance.
CSP group (2, ablated in arm M-): distinct variable-sets per clause (G/m), largest number of clauses sharing one
    variable set. These are the designer-intent features named in HANDOFF (a "clause groups over the same variable
    set" count); they say "many clauses on identical variable triples", which is what XOR groups look like.
Graph (8): log2 n, log2 m, m/n, kind one-hot (shortest, widest, hops), mean weight, k/n (0 unless hop question).
"""
from __future__ import annotations

import math

from ..costs import Ledger

CSP_GENERIC = ("log2_n", "log2_m", "m_over_n", "w1", "w2", "w3", "w4p", "max_w", "occ_mean", "occ_cv", "neg_frac",
               "pol_imb")
CSP_GROUP = ("groups_per_clause", "max_group")
GRAPH = ("log2_n", "log2_m", "m_over_n", "k_shortest", "k_widest", "k_hops", "w_mean", "k_over_n")


def csp_features(sc, led: Ledger, groups: bool = True) -> list[float]:
    n, m = len(sc.names), len(sc.clauses)
    wc = [0, 0, 0, 0]
    occ = [0] * n
    pos = [0] * n
    neg_lits = 0
    max_w = 0
    for c in sc.clauses:
        led.tick(len(c) + 1)  # each literal once, plus the clause header
        w = len(c)
        wc[min(w, 4) - 1] += 1
        max_w = max(max_w, w)
        for i, v in c:
            occ[i] += 1
            if v:
                pos[i] += 1
            else:
                neg_lits += 1
    L = sum(occ)
    led.tick(2 * n)  # two passes over the per-variable counters
    mean = L / max(n, 1)
    var = sum((o - mean) ** 2 for o in occ) / max(n, 1)
    imb = sum(abs(2 * p - o) / o for p, o in zip(pos, occ) if o) / max(n, 1)
    f = [math.log2(max(n, 1)), math.log2(max(m, 1)), m / max(n, 1),
         wc[0] / max(m, 1), wc[1] / max(m, 1), wc[2] / max(m, 1), wc[3] / max(m, 1), float(max_w),
         mean, (math.sqrt(var) / mean) if mean else 0.0, neg_lits / max(L, 1), imb]
    if groups:
        f += csp_group_features(sc, led)
    return f


def csp_group_features(sc, led: Ledger) -> list[float]:
    m = len(sc.clauses)
    cnt: dict = {}
    for c in sc.clauses:
        led.tick(len(c) * len(c) + 1)  # sort the clause's variables (charged quadratically) and one dict access
        key = tuple(sorted(i for i, _ in c))
        cnt[key] = cnt.get(key, 0) + 1
    led.tick(len(cnt))
    return [len(cnt) / max(m, 1), float(max(cnt.values()) if cnt else 0)]


def graph_features(sg, led: Ledger) -> list[float]:
    n, m = len(sg.names), len(sg.edges)
    led.tick(m + 1)
    wsum = sum(w for _, _, w in sg.edges)
    return [math.log2(max(n, 1)), math.log2(max(m, 1)), m / max(n, 1),
            float(sg.kind == "shortest_path"), float(sg.kind == "widest_path"), float(sg.kind == "hop_reach"),
            wsum / max(m, 1), (sg.k / max(n, 1)) if sg.k is not None else 0.0]
