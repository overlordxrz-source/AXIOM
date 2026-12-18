"""Reviewer's independent evaluator of Definition 2.2 leaf regret (no run formula, no repo code).

leaf(n,S,a) = sup_{t in [0,1]} min_{0<=j<=n} sup_{a' in Delta_n, a'_S = a_S} c_{a'}(j,t).

Inner sup: c_{a'}(j,t) is a sum of terms lam_i * max(0, affine(a'_i)), hence convex in a'; the fibre is
a compact polytope, so the sup is attained at a vertex. Every vertex of {0<=a'_1<=...<=a'_n<=1, a'_S=a_S}
has each free coordinate equal to 0, 1, or a fixed read value (at a vertex, n-|S| independent tight
constraints chain every free coordinate to a bound or a fixed coordinate). We enumerate ALL sorted
points whose free coordinates take values in V = {0,1} U {a_s}; this finite set lies in the fibre and
contains every vertex, so the max over it equals the sup over the fibre. (No product structure used.)

Outer sup over t: on each closed interval [p,q] between consecutive elements of V, each c_{pt}(j,.)
is affine in t (every coordinate of every candidate point lies in V, so its sign pattern is fixed).
Hence G_j = max_pt c_pt(j,.) is convex piecewise affine there and H = min_j G_j attains its max over
[p,q] at p, q, or a crossing of two affine pieces. We evaluate H EXACTLY (direct formula) at p, q and
at every pairwise intersection of the affine pieces lying in (p,q). Since V contains 0 and 1, the
intervals cover [0,1].
"""
from fractions import Fraction as Fr
from itertools import combinations


def lam(i):
    return Fr(1, 2 ** (i + 1))


def cost(ap, j, t):
    s = Fr(0)
    for i, v in enumerate(ap, start=1):
        if i <= j:
            if v > t:
                s += lam(i) * (v - t)
        else:
            if t > v:
                s += lam(i) * (t - v)
    return s


def fibre_points(n, S, a, V):
    pts = []

    def rec(k, prev, cur):
        if k > n:
            pts.append(tuple(cur))
            return
        if k in S:
            v = a[k - 1]
            if v >= prev:
                rec(k + 1, v, cur + [v])
            return
        for v in V:
            if v >= prev:
                rec(k + 1, v, cur + [v])

    rec(1, Fr(0), [])
    return pts


def leaf(n, S, a, return_t=False):
    S = set(S)
    V = sorted(set([Fr(0), Fr(1)] + [a[s - 1] for s in S]))
    pts = fibre_points(n, S, a, V)
    assert pts, "empty fibre?"

    def H(t):
        return min(max(cost(p, j, t) for p in pts) for j in range(n + 1))

    best, bt = Fr(-1), None
    for p_, q_ in zip(V, V[1:]):
        lines = set()
        mid = (p_ + q_) / 2
        for j in range(n + 1):
            for pt in pts:
                sl, ic = Fr(0), Fr(0)
                for i, v in enumerate(pt, start=1):
                    if i <= j and v > mid:      # v >= q_
                        sl -= lam(i); ic += lam(i) * v
                    elif i > j and v < mid:     # v <= p_
                        sl += lam(i); ic -= lam(i) * v
                lines.add((sl, ic))
        cands = {p_, q_}
        L = list(lines)
        for (s1, i1), (s2, i2) in combinations(L, 2):
            if s1 != s2:
                t = (i2 - i1) / (s1 - s2)
                if p_ < t < q_:
                    cands.add(t)
        for t in cands:
            h = H(t)
            if h > best:
                best, bt = h, t
    if len(V) == 1:
        raise ValueError
    return (best, bt) if return_t else best
