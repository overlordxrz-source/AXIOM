"""F010k: search for one-world lower bounds by alternating ascent. Given w, each K-set S keeps its binding run; an exact LP
(max delta s.t. each chosen run >= delta, w sorted in [0,1]) gives w' with OW(w') >= delta >= OW(w). Every reported bound is
OW(w) recomputed exactly at the final w, so it is a valid lower bound on A(n,K) whatever the search did.
python -m experiments.f010k_search OUT"""
import json, random, sys, time
from fractions import Fraction as Q
from itertools import combinations
from experiments.f010_adaptive import U
from experiments.f010k_dc import D, OW, runs, world, equaliser


def simplex_max(c, A, b):
    """max c.x s.t. A x <= b, x >= 0, with b >= 0 (origin feasible). Dense tableau, exact, Bland's rule."""
    m, n = len(A), len(c)
    T = [list(A[i]) + [Q(int(i == j)) for j in range(m)] + [b[i]] for i in range(m)]
    z = [-x for x in c] + [Q(0)] * m + [Q(0)]; basis = [n + i for i in range(m)]
    while True:
        e = next((j for j in range(n + m) if z[j] < 0), None)
        if e is None: break
        rows = [(T[i][-1] / T[i][e], basis[i], i) for i in range(m) if T[i][e] > 0]
        if not rows: raise ValueError('unbounded')
        _, _, r = min(rows)
        p = T[r][e]; T[r] = [x / p for x in T[r]]
        for i in range(m):
            if i != r and T[i][e] != 0:
                f = T[i][e]; T[i] = [x - f * y for x, y in zip(T[i], T[r])]
        f = z[e]; z = [x - f * y for x, y in zip(z, T[r])]; basis[r] = e
    x = [Q(0)] * (n + m)
    for i, bi in enumerate(basis): x[bi] = T[i][-1]
    return z[-1], x[:n]


def binding(w, K, rng):
    """for each S, one run of maximal cost (ties broken at random): (lo index or None, hi index or None, coef)"""
    n = len(w); ch = []
    for S in combinations(range(n), K):
        best, opts = None, []
        for i, j in runs(n, set(S)):
            lo = w[i - 1] if i > 0 else Q(0); hi = w[j] if j < n else Q(1); coef = Q(1, 2 ** i) * U(j - i, 0); v = (hi - lo) * coef
            if best is None or v > best: best, opts = v, [(i - 1 if i > 0 else None, j if j < n else None, coef)]
            elif v == best: opts.append((i - 1 if i > 0 else None, j if j < n else None, coef))
        ch.append(rng.choice(opts))
    return ch


def lp_step(n, ch):
    """variables w_0..w_{n-1}, delta. Rows: w_i - w_{i+1} <= 0; w_{n-1} <= 1; delta - coef (hi - lo) <= 0."""
    A, b = [], []
    for i in range(n - 1):
        row = [Q(0)] * (n + 1); row[i], row[i + 1] = Q(1), Q(-1); A.append(row); b.append(Q(0))
    row = [Q(0)] * (n + 1); row[n - 1] = Q(1); A.append(row); b.append(Q(1))
    for lo, hi, coef in ch:
        row = [Q(0)] * (n + 1); row[n] = Q(1); rhs = Q(0)
        if hi is None: rhs += coef
        else: row[hi] -= coef
        if lo is not None: row[lo] += coef
        A.append(row); b.append(rhs)
    val, x = simplex_max([Q(0)] * n + [Q(1)], A, b)
    return tuple(x[:n]), val


def ascend(w, K, rng, iters=40):
    cur = OW(w, K)
    for _ in range(iters):
        w2, d = lp_step(len(w), binding(w, K, rng)); v = OW(w2, K)
        assert v >= d                                          # each S keeps a run worth >= d
        if v <= cur: break
        w, cur = w2, v
    return w, cur


if __name__ == '__main__':
    out = open(sys.argv[1], 'x'); say = lambda **r: print(json.dumps(r), file=out, flush=True); rng = random.Random(1)
    # control: the LP ascent recovers the equaliser value at K = n-1 from random starts, and the known witnesses
    for n in (3, 4, 5, 6):
        best = max(ascend(tuple(sorted(Q(rng.randrange(25), 24) for _ in range(n))), n - 1, rng)[1] for _ in range(6))
        say(control='ascent at K=n-1 from 6 random starts', n=n, best=str(best), equaliser=str(equaliser(n)[1]), equal=best == equaliser(n)[1])
    for n in range(5, 10):
        for K in range(2, n - 1):
            t0 = time.time(); d = D(n, K)[0]; starts = [world(n, K)] + [tuple(sorted(Q(rng.randrange(97), 96) for _ in range(n))) for _ in range(11)]
            best, arg = Q(-1), None
            for s in starts:
                w, v = ascend(s, K, rng)
                if v > best: best, arg = v, w
                if best == d: break
            say(n=n, K=K, D=str(d), OW_best=str(best), exact=best == d, ratio=float(best / d), world=[str(x) for x in arg], sec=round(time.time() - t0, 1))
