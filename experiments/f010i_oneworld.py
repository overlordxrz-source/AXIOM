"""F010i: one-world lower bound LB1 = sup_w min_{|R|=K} reg(F(w,R)) for the adaptive reader. Forecast: results/F010i/FORECAST.md.
Fibre maximum at vertices (prefix of each gap's unread coordinates at its lower end, rest at upper end). t on a finite set
(lower bound). Search in floats, then the best world is re-evaluated in exact rationals. python -m experiments.f010i_oneworld OUT"""
import json, sys
from fractions import Fraction as Q
from itertools import combinations, combinations_with_replacement as cwr, product
from experiments.f010_adaptive import B, U

lam = lambda i: Q(1, 2 ** (i + 1))  # 1-based


def vertices(w, R):
    """Extreme worlds of the fibre: read coordinates fixed; each maximal run of unread coordinates between neighbours."""
    n = len(w); runs, i = [], 0
    while i < n:
        if i in R: i += 1; continue
        j = i
        while j < n and j not in R: j += 1
        lo = w[i - 1] if i > 0 else 0; hi = w[j] if j < n else 1
        runs.append((i, j, lo, hi)); i = j
    out = []
    for splits in product(*[range(j - i + 1) for i, j, _, _ in runs]):
        a = list(w)
        for (i, j, lo, hi), s in zip(runs, splits):
            for k in range(i, j): a[k] = lo if k - i < s else hi
        out.append(tuple(a))
    return out


def reg(w, R, ts, num):
    """Worst over t in ts of best slot of worst vertex cost. num = float or Fraction."""
    n = len(w); V = vertices(w, R); L = [num(lam(i + 1)) for i in range(n)]; best_t = num(0)
    for t in ts:
        m = None
        for j in range(n + 1):
            c = max(sum(L[i] * max(a[i] - t, 0) for i in range(j)) + sum(L[i] * max(t - a[i], 0) for i in range(j, n)) for a in V)
            m = c if m is None or c < m else m
        best_t = max(best_t, m)
    return best_t


def lb1(w, K, ts, num):
    return min(reg(w, set(R), ts, num) for R in combinations(range(len(w)), K))


def run(n, K, vals, tden):
    ts = [Q(h, tden) for h in range(tden + 1)]
    tsf = [float(t) for t in ts]; best, arg = -1.0, None
    for w in cwr(vals, n):
        v = lb1(tuple(float(x) for x in w), K, tsf, float)
        if v > best + 1e-15: best, arg = v, w
    exact = lb1(tuple(arg), K, ts, Q)
    b, v0 = B(n, K)
    return dict(n=n, K=K, vals=[str(x) for x in vals], tden=tden, LB1=str(exact), LB1_float=float(exact), B=str(b),
                equal=exact == b, world=[str(x) for x in arg], v0=str(v0))


if __name__ == '__main__':
    # controls: reviewer's witnesses
    assert lb1((Q(0), Q(1, 5), Q(1)), 2, [Q(h, 40) for h in range(41)], Q) == Q(1, 40)
    assert lb1((Q(0), Q(1, 5), Q(1, 5), Q(1)), 3, [Q(h, 40) for h in range(41)], Q) == Q(1, 80)
    # negative control: a world with all prices equal leaves nothing to learn by reading; LB1 must be < B
    assert lb1((Q(1, 2),) * 4, 3, [Q(h, 40) for h in range(41)], Q) < Q(1, 80)
    out = open(sys.argv[1], 'x')
    for n in range(3, 8):
        for K in range(2, n):
            _, v0 = B(n, K); tden = 4 * v0.denominator
            r = run(n, K, (Q(0), v0, Q(1)), tden); print(json.dumps(r), file=out, flush=True)
