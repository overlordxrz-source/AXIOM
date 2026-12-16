"""F010c. Exact checks of V(n,n-1), then a floating-point search for linear messages at n=3,k=1. JSON to stdout."""
from fractions import Fraction as Q
from itertools import combinations
import json
import random
import numpy as np


def lam(n):
    return [Q(1, 2**(i+2)) for i in range(n)]


def regret(a, j, t, L):
    return (sum(l*max(x-t, 0) for l, x in zip(L[:j], a[:j])) + sum(l*max(t-x, 0) for l, x in zip(L[j:], a[j:])))


def worst(points, L):
    """Exact sup over t in [1,2] of min_j max_points R. Piecewise linear: evaluate at kinks and at all pairwise
    crossings of the linear pieces between consecutive kinks."""
    n = len(L)
    kinks = sorted({Q(1), Q(2), *(x for p in points for x in p)})
    best = Q(0)
    def f(t):
        return min(max(regret(p, j, t, L) for p in points) for j in range(n+1))
    for lo, hi in zip(kinks, kinks[1:]):
        lines = {(regret(p, j, lo, L), regret(p, j, hi, L)) for p in points for j in range(n+1)}
        ts = {lo, hi}
        for (a, b), (c, d) in combinations(lines, 2):
            den = (b-a)-(d-c)
            if den and 0 < (c-a)/den < 1:
                ts.add(lo+(hi-lo)*(c-a)/den)
        best = max(best, *map(f, ts))
    return best


def fibre(a, u):
    """End points of {a+cu} inside the closed chamber 1<=a1<=...<=an<=2."""
    lo, hi = None, None
    g = [a[0]-1]+[y-x for x, y in zip(a, a[1:])]+[2-a[-1]]
    d = [u[0]]+[y-x for x, y in zip(u, u[1:])]+[-u[-1]]
    for x, y in zip(g, d):                # x + c y >= 0
        if y > 0: lo = -x/y if lo is None else max(lo, -x/y)
        if y < 0: hi = -x/y if hi is None else min(hi, -x/y)
    return [[x+c*v for x, v in zip(a, u)] for c in (lo, hi)]


def exact():
    rng, out = random.Random(101), {}
    for n in range(1, 7):
        L, D = lam(n), Q(1, 8*(2**n-1))
        kernels = dict(alternating=[(-1)**i/l for i, l in enumerate(L)])
        if n > 1:
            kernels.update(same_sign=[1/l for l in L], unweighted=[Q((-1)**i) for i in range(n)])
        rec = {}
        for name, u in kernels.items():
            top, trials = Q(0), 0
            starts = [sorted(Q(rng.randrange(0, 1001), 1000)+1 for _ in range(n)) for _ in range(40 if n < 5 else 12)]
            # longest chord: start at the vertex where every gap that grows is zero
            d = [u[0]]+[y-x for x, y in zip(u, u[1:])]+[-u[-1]]
            neg = [max(-x, 0) for x in d]
            gaps, s, v = [x/sum(neg) for x in neg], Q(1), []
            for x in gaps[:-1]:
                s += x
                v.append(s)
            full = worst(fibre(v, u), L)
            for a in starts:
                top = max(top, worst(fibre(a, u), L))
                trials += 1
            rec[name] = dict(full_chord=str(full), random_max=str(top), trials=trials,
                             within=bool(max(full, top) <= D), equals=bool(full == D))
        out[n] = dict(target=str(D), **rec)
        assert rec['alternating']['within'] and rec['alternating']['equals'], n
        if n > 1:
            assert not rec['same_sign']['within'] and not rec['unweighted']['within'], n
    corners = [[Q(1), Q(1)], [Q(1), Q(2)], [Q(2), Q(2)]]
    assert worst(corners, lam(2)) == Q(3, 20) and worst([[Q(5, 4), Q(3, 2)]], lam(2)) == 0
    return out


def linear(c, S=160, Tn=640):
    """n=3,k=1: sup over levels and t of min_j max over fibre vertices. c = positive or signed weights."""
    L = np.array([.25, .125, .0625])
    V = np.array([[0, 0, 0], [0, 0, 1], [0, 1, 1], [1, 1, 1.]])
    m = V @ c
    t = np.linspace(0, 1, Tn+1)
    best = 0.
    for s in np.linspace(m.min(), m.max(), S+1):
        pts = [V[i] for i in range(4) if abs(m[i]-s) < 1e-12]
        for i, j in combinations(range(4), 2):
            if (m[i]-s)*(m[j]-s) < 0:
                pts.append(V[i]+(s-m[i])/(m[j]-m[i])*(V[j]-V[i]))
        p = np.array(pts)[:, :, None]
        up, dn = L[None, :, None]*np.clip(p-t, 0, None), L[None, :, None]*np.clip(t-p, 0, None)
        r = np.stack([(up[:, :j].sum(1)+dn[:, j:].sum(1)).max(0) for j in range(4)]).min(0)
        best = max(best, r.max())
    return best


def search():
    rng = np.random.default_rng(101)
    cands = [(linear(np.array([1, x, y]), 60, 240), x, y) for x in np.linspace(-1.5, 1.5, 31) for y in np.linspace(-1.5, 1.5, 31)]
    cands.sort()
    tops = []
    for v, x, y in cands[:6]:
        w = .1
        while w > 2e-4:
            xs = [(linear(np.array([1, x+dx, y+dy])), x+dx, y+dy) for dx, dy in rng.normal(size=(14, 2))*w]
            b = min(xs)
            if b[0] < linear(np.array([1, x, y]))-1e-9: _, x, y = b
            else: w /= 2
        tops.append((linear(np.array([1, x, y]), 480, 1920), x, y))
    b = min(tops)
    return dict(best=b[0], weights=[1, b[1], b[2]], lower=3/64, ratio=b[0]*64/3,
                geometric_4_2_1=linear(np.array([4, 2, 1.]), 480, 1920), store_first=linear(np.array([1., 0, 0]), 480, 1920),
                starts=[list(map(float, x)) for x in tops], old_upper=3/32)


if __name__ == '__main__':
    print(json.dumps(dict(exact=exact(), n3k1=search()), indent=1, default=float))
