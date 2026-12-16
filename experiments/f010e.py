"""F010e: head-tail message on all 1<=k<n<=9. Float levels x t grid (kinks included), exact extremal value. JSON."""
from fractions import Fraction as Q
import json
import numpy as np
from experiments.f010c import lam, regret
from experiments.f010d import chord_polytope


def constants(n, k):
    L, p, M = lam(n), k+1, 2**(k+2)
    W = sum(L[p-1:]); W1 = W-L[p-1]
    S = 3*M-8+1/W
    inside = W1 == 0 or M-8 <= 1/W1-1/W
    return 1/S, (1/S if inside else 1/(2*M+1/W1)), inside, [2/x for x in L[:p-1]]+[M+1/W]


def sup_float(points, L, extra=()):
    p = np.array([[float(x) for x in v] for v in points])
    l = np.array([float(x) for x in L])
    t = np.unique(np.concatenate([np.linspace(1, 2, 2001), p.ravel(), np.array([float(x) for x in extra])]))
    up = l[None, :, None]*np.clip(p[:, :, None]-t, 0, None)
    dn = l[None, :, None]*np.clip(t-p[:, :, None], 0, None)
    return np.stack([(up[:, :j].sum(1)+dn[:, j:].sum(1)).max(0) for j in range(len(l)+1)]).min(0).max()


def longest(u):
    d = [u[0]]+[y-x for x, y in zip(u, u[1:])]+[-u[-1]]
    neg = [max(-x, 0) for x in d]
    s, v = Q(1), []
    for x in neg[:-1]:
        s += x/sum(neg); v.append(s)
    return v


def main():
    rng, out = np.random.default_rng(303), {}
    for n in range(2, 10):
        for k in range(1, n):
            low, cap, inside, w = constants(n, k)
            p, L = k+1, lam(n)
            u = [(-1)**i*x for i, x in enumerate(w)]
            full = longest(u)
            levels = [full]+[[Q(1)+Q(1, 10**6)*(i+1) for i in range(p)]]
            for s in (1, .5, .1, .02):          # random heads, including ones crowded near price 1
                for _ in range(30):
                    levels.append([1+Q(int(x), 10**7) for x in np.sort(rng.choice(np.arange(1, int(s*10**7)), p, replace=False))])
            for a in (Q(1, 4), Q(1, 2), Q(3, 4), Q(9, 10)):    # shrink the longest chord towards price 1
                levels.append([1+(x-1)*a+Q(i+1, 10**9) for i, x in enumerate(full)])
            vals = []
            for a in levels:
                pts = chord_polytope(n, p, u, a)
                A, B = sorted((pts[0][p-1], pts[-1][p-1]))
                W = sum(L[p-1:]); W1 = W-L[p-1]
                cuts = [A+cap/W, B-cap/L[p-1]]+([A+cap/W1] if W1 else [])
                vals.append(sup_float(pts, L, [c for c in cuts if 1 <= c <= 2]))
            # exact certificate at the claimed extremal configuration
            if inside:
                pts = chord_polytope(n, p, u, full)
                A, t = min(q[p-1] for q in pts), None
                t = A+cap/sum(L[p-1:])
            else:
                pts = [[Q(1)]*(n-r)+[Q(2)]*r for r in range(n-p+1)]     # limit of heads tending to 1
                t = 1+cap/sum(L[p:])
            cert = min(max(regret(v, j, t, L) for v in pts) for j in range(n+1))
            top = max(vals)
            out[f'{n},{k}'] = dict(lower=str(low), claim=str(cap), inside=inside, exact_at_extremal=str(cert),
                                   grid_max=top, ok=bool(top <= float(cap)+1e-9 and cert == cap),
                                   control_fails=bool(not (top <= .99*float(cap)+1e-9)), ratio_to_lower=float(cap/low))
    bad = [k for k, v in out.items() if not (v['ok'] and v['control_fails'])]
    outside = [k for k, v in out.items() if not v['inside']]
    print(json.dumps(dict(pairs=len(out), violations=bad, outside=outside,
                          max_ratio=max(v['ratio_to_lower'] for v in out.values()), detail=out), indent=1))


if __name__ == '__main__':
    main()
