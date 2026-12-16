"""F010d: exact head-tail fibres; floating-point linear search at n=4,k=1. JSON to stdout."""
from fractions import Fraction as Q
from itertools import combinations
import json
import numpy as np
from experiments.f010c import lam, worst, regret


def bounds(n, k):
    L, p = lam(n), k+1
    l, w = L[p-1], sum(L[p-1:])
    S = sum(2/x for x in L[:p-1])+1/l+1/w
    return 1/S, (1/(1/(w-l)+2/(3*l)) if n >= k+2 else Q(0)), [2/x for x in L[:p-1]]+[1/l+1/w]


def chord_polytope(n, p, u, a):
    """Vertices of {first p prices on a+cu, later prices free, all ordered in [1,2]}."""
    g = [a[0]-1]+[y-x for x, y in zip(a, a[1:])]
    d = [u[0]]+[y-x for x, y in zip(u, u[1:])]
    g.append(2-a[-1]); d.append(-u[-1])
    lo = max(-x/y for x, y in zip(g, d) if y > 0)
    hi = min(-x/y for x, y in zip(g, d) if y < 0)
    out = []
    for c in (lo, hi):
        h = [x+c*v for x, v in zip(a, u)]
        for r in range(n-p+1):            # later prices: some stay at a_p, the rest at 2
            out.append(h+[h[-1]]*(n-p-r)+[Q(2)]*r)
    return out


def exact():
    import random
    rng, res = random.Random(202), {}
    for n, k in ((3, 1), (4, 1), (4, 2), (5, 1)):
        low, U, w = bounds(n, k)
        p, L = k+1, lam(n)
        u = [(-1)**i*x for i, x in enumerate(w)]
        starts = []
        # full-length chords (sum of widths one) and regular/random points of the head chamber
        s, v = Q(1), []
        dd = [u[0]]+[y-x for x, y in zip(u, u[1:])]+[-u[-1]]
        neg = [max(-x, 0) for x in dd]
        for x in neg[:-1]:
            s += x/sum(neg); v.append(s)
        starts.append(v)
        if p == 2:
            # every level: walk the boundary 1=a1<=a2 then a2=2
            starts += [[Q(1), 1+Q(i, 60)] for i in range(1, 60)]+[[1+Q(i, 60), Q(2)] for i in range(1, 60)]
        else:
            starts += [sorted(Q(rng.randrange(1, 1000), 1000)+1 for _ in range(p)) for _ in range(60)]
        vals = [worst(chord_polytope(n, p, u, a), L) for a in starts]
        cap = max(low, U)
        res[f'{n},{k}'] = dict(lower=str(low), U=str(U), claimed=str(cap), reached=str(max(vals)), reached_float=float(max(vals)),
                               full_chord=str(vals[0]), levels=len(vals), ok=max(vals) <= cap)
        assert max(vals) <= cap, (n, k)
    assert res['3,1']['claimed'] == res['3,1']['reached'] == '3/64'
    u = [Q(5), Q(-3)]                     # kernel of 3a1+5a2
    bad = max(worst(chord_polytope(3, 2, u, a), lam(3)) for a in
              [[Q(1), 1+Q(i, 60)] for i in range(1, 60)]+[[1+Q(i, 60), Q(2)] for i in range(1, 60)])
    assert bad > Q(3, 64)
    res['control_swapped'] = str(bad)
    return res


def linear(c, S, Tn):
    n = len(c)
    L = np.array([2.**-(i+2) for i in range(n)])
    V = np.array([[0.]*(n-r)+[1.]*r for r in range(n+1)])
    m, t, best = V @ c, np.linspace(0, 1, Tn+1), 0.
    for s in np.linspace(m.min(), m.max(), S+1):
        pts = [V[i] for i in range(n+1) if abs(m[i]-s) < 1e-12]
        pts += [V[i]+(s-m[i])/(m[j]-m[i])*(V[j]-V[i]) for i, j in combinations(range(n+1), 2) if (m[i]-s)*(m[j]-s) < 0]
        p = np.array(pts)[:, :, None]
        up, dn = L[None, :, None]*np.clip(p-t, 0, None), L[None, :, None]*np.clip(t-p, 0, None)
        best = max(best, np.stack([(up[:, :j].sum(1)+dn[:, j:].sum(1)).max(0) for j in range(n+1)]).min(0).max())
    return best


def search():
    rng = np.random.default_rng(202)
    ax = np.linspace(-.6, 1.2, 10)
    cands = sorted((linear(np.array([1, x, y, z]), 40, 160), x, y, z) for x in ax for y in ax for z in ax)
    tops = []
    for v, *w in cands[:6]:
        w, step = np.array(w), .12
        cur = linear(np.r_[1, w], 120, 480)
        while step > 5e-4:
            new = [(linear(np.r_[1, w+d], 120, 480), tuple(w+d)) for d in rng.normal(size=(16, 3))*step]
            b = min(new)
            if b[0] < cur-1e-9: cur, w = b[0], np.array(b[1])
            else: step /= 2
        tops.append((linear(np.r_[1, w], 480, 1920), *w))
    tops.sort()
    return dict(best=tops[0][0], weights=[1, *tops[0][1:]], lower=7/144, ratio=tops[0][0]*144/7, starts=[list(map(float, x)) for x in tops])


if __name__ == '__main__':
    print(json.dumps(dict(exact=exact(), n4k1=search()), indent=1, default=float))
