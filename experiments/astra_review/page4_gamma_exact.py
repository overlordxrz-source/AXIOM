"""Exact version of page4_gamma_continuum: losses are maxima of linear forms in v (x at an endpoint: 0, v or 1), so the
worst case over v of min_j max(pieces) is attained at an endpoint or at an intersection of two pieces. Enumerate all
pieces as linear forms a + b v, all pairwise intersections in [0,1], evaluate exactly there."""
import sys; sys.path.insert(0, '.')
from fractions import Fraction as Q
from itertools import combinations
from experiments.f010k_dc import D
n = 4; lam = [None] + [Q(1, 2 ** (i + 1)) for i in range(1, n + 1)]
U0 = {m: D(m, 0)[0] for m in range(1, n + 1)}
def pieces(reads, cI, cR):   # reads: pos -> (a, b) meaning a + b v ; returns list of linear forms (a, b)
    out = []; i = 1
    while i <= n:
        if i in reads: i += 1; continue
        s = i
        while i <= n and i not in reads: i += 1
        e = i - 1; lo = reads.get(s - 1, (Q(0), Q(0))); hi = reads.get(e + 1, (Q(1), Q(0)))
        rng = (hi[0] - lo[0], hi[1] - lo[1])
        c = cI * Q(1, 2 ** (s - 1)) * U0[e - s + 1]
        if c: out.append((c * rng[0], c * rng[1]))
        for k in range(s, e + 1):
            c = cR * lam[k] / 2
            if c: out.append((c * rng[0], c * rng[1]))
    return out
def solve(cI, cR):
    best = None
    for r in range(1, n + 1):
        V = (Q(0), Q(1))
        fam = {}
        for j in range(1, n + 1):
            if j == r: continue
            ends = [(Q(0), Q(0)), V] if j < r else [V, (Q(1), Q(0))]
            fam[j] = [p for x in ends for p in pieces({r: V, j: x}, cI, cR)]
        allp = [p for ps in fam.values() for p in ps]
        cands = {Q(0), Q(1)}
        for (a1, b1), (a2, b2) in combinations(allp, 2):
            if b1 != b2:
                v = (a2 - a1) / (b1 - b2)
                if 0 <= v <= 1: cands.add(v)
        f = lambda v: min(max(a + b * v for a, b in ps) for ps in fam.values())
        worst, arg = max((f(v), v) for v in cands)
        print('  opening', r, 'value', worst, 'at v =', arg, f'({len(cands)} breakpoints)', flush=True)
        best = worst if best is None or worst < best else best
    return best
print('task I:'); AI = solve(Q(1), Q(0))
print('task R:'); AR = solve(Q(0), Q(1))
print('joint:'); G = solve(1 / AI, 1 / AR)
print('RESULT exact', dict(A_I=str(AI), A_R=str(AR), Gamma=str(G), matches=(AI == Q(3, 104), AR == Q(1, 40), G == Q(65, 63))))
