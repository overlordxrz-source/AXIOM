"""F010j: read out an optimal grid policy for the adaptive reader (same game as experiments/f010_adaptive.py, re-implemented
with a policy readout; the value is checked against the committed solver). python -m experiments.f010j_policy OUT n K G"""
import json, sys
from fractions import Fraction as Q
from functools import lru_cache
from itertools import combinations_with_replacement as cwr
from experiments.f010_adaptive import game

lam = lambda i: Q(1, 2 ** (i + 1))


def solve(n, K, G):
    worlds = list(cwr(range(G + 1), n)); ts = [Q(h, 2 * G) for h in range(2 * G + 1)]

    @lru_cache(None)
    def regret(ws):
        w = Q(0)
        for t in ts:
            best = None
            for j in range(n + 1):
                c = max(sum(lam(i + 1) * max(Q(a[i], G) - t, 0) for i in range(j)) + sum(lam(i + 1) * max(t - Q(a[i], G), 0) for i in range(j, n)) for a in ws)
                best = c if best is None or c < best else best
            w = max(w, best)
        return w
    pol = {}

    @lru_cache(None)
    def val(known, left):
        ws = tuple(a for a in worlds if all(a[i] == v for i, v in known))
        if left == 0 or len(ws) == 1: return regret(ws)
        read = {i for i, _ in known}; best, arg = None, None
        for i in range(n):
            if i in read: continue
            w = max(val(tuple(sorted(known + ((i, v),))), left - 1) for v in sorted({a[i] for a in ws}))
            if best is None or w < best: best, arg = w, i
        pol[known] = (arg, best)
        return best
    v = val((), K)
    return v, pol


def tree(pol, n, G, known=(), depth=0, out=None):
    """Policy tree under optimal play; groups values that lead to the same next index."""
    out = [] if out is None else out
    if known not in pol: return out
    i, v = pol[known]
    out.append(dict(depth=depth, known=[[k, x] for k, x in known], read=i + 1, value=str(v)))
    lo = max([x for k, x in known if k < i], default=0); hi = min([x for k, x in known if k > i], default=G)
    for x in range(lo, hi + 1):
        tree(pol, n, G, tuple(sorted(known + ((i, x),))), depth + 1, out)
    return out


if __name__ == '__main__':
    n, K, G = map(int, sys.argv[2:5])
    v, pol = solve(n, K, G)
    ref = game(n, K, G)
    assert str(v) == ref['A_G'], (v, ref['A_G'])  # control: same value as the committed solver
    t = tree(pol, n, G)
    json.dump(dict(n=n, K=K, G=G, A_G=str(v), tree=t), open(sys.argv[1], 'x'))
    for r in t:
        if r['depth'] <= 2: print('  ' * r['depth'], 'known', r['known'], '-> read a%d' % r['read'], r['value'])
