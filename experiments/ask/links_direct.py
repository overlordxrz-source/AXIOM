"""The same lives with far less calculation: solve for the re-coding instead of trying all of them. Needs links_exact.py beside it. python links_direct.py LIVES SEED
Domain 1 is asked without looking at the list. Then each (old rule, matching) gives its re-coding c,t from two equations: 2s solves. free = weight on "no link".
'known matching' = the list holds each of the 930 different kinds of rule once and the system is told which name belongs to which half: this must equal 'told only that each half is a line'."""
import sys, numpy as np
from links_exact import P, B, D, K, cost
I = np.array([0] + [pow(i, -1, P) for i in range(1, P)])
def life(g, rules, free, match):
    a, b = rules; s = len(a); U = np.stack([g.permutation(P)[:D] for _ in (0, 1)], 1); j0, o0, c0, t0 = g.integers(s), g.integers(match), g.integers(1, P), g.integers(P)
    def pred(j, o, c, t, d): x = [U[d, 0], U[d, 1]][::-1 if o else 1]; return (a[j, 0] * (c * x[0] + t) + b[j, 0]) % P, (a[j, 1] * (c * x[1] + t) + b[j, 1]) % P
    k = pred(j0, o0, c0, t0, 0); bill = [cost(np.full(K, 1 / K), k[0] * P + k[1])]; ev = 0; L = []
    for j in range(s):
        for o in range(match):
            v = [U[0, 0], U[0, 1]][::-1 if o else 1]; x = [(k[i] - b[j, i]) * I[a[j, i]] % P for i in (0, 1)]; ev += 1
            if v[0] != v[1]:
                c = (x[0] - x[1]) * I[(v[0] - v[1]) % P] % P
                if c: L.append((j, o, c, (x[0] - c * v[0]) % P))
            elif x[0] == x[1]: L += [(j, o, c, (x[0] - c * v[0]) % P) for c in range(1, P)]; ev += 30
    left = [len(L)]; f = free / K; w = (1 - free) / (s * match * 930)
    for d in range(1, D):
        q = [pred(*l, d) for l in L]; q = [int(x * P + y) for x, y in q]; ev += len(L) if len(L) > 1 or d < 3 else 0; k = pred(j0, o0, c0, t0, d); k = int(k[0] * P + k[1])
        ww = np.full(K, f / K) + np.bincount(q, minlength=K) * w; bill.append(cost(ww / ww.sum(), k)); f /= K; L = [l for l, z in zip(L, q) if z == k]; left.append(len(L))
    return bill, ev, left[:3]
def show(name, R):
    T = np.array([r[0] for r in R]); t = T.sum(1); print(f'{name}: total {t.mean():.0f} +-{1.96 * t.std(ddof=1) / len(t) ** .5:.0f}; by domain', *(f'{v:.0f}' for v in T.mean(0)[:4]), f'| calculations {np.mean([r[1] for r in R]):.0f} | left', *(f'{v:.2f}' for v in np.mean([r[2] for r in R], 0)), flush=True)
if __name__ == '__main__':
    n, s0 = int(sys.argv[1]), int(sys.argv[2]); rnd = lambda g, s: (g.integers(1, P, (s, 2)), g.integers(0, P, (s, 2)))
    for s in (1, 8, 64):
        show(f'{s} old rules', [life(g, rnd(g, s), .5, 2) for g in (np.random.default_rng([z, s, 11]) for z in range(s0, s0 + n))])
    m = max(20, n // 5)
    for f in (.5, 0.): show(f'465 random rules, weight {f} on no link', [life(g, rnd(g, 465), f, 2) for g in (np.random.default_rng([z, 465, 11]) for z in range(s0, s0 + m))])
    C, S = (x.ravel() for x in np.meshgrid(np.arange(1, P), np.arange(P), indexing='ij')); allr = np.stack([0 * C + 1, C], 1), np.stack([0 * S, S], 1)
    for f, mt in ((0., 1), (.5, 1), (0., 2)): show(f'all 930 kinds once, weight {f} on no link, matching {"told" if mt == 1 else "not told"}', [life(np.random.default_rng([z, 5]), allr, f, mt) for z in range(s0, s0 + m)])
    g = np.random.default_rng(s0); print('share of the 930 kinds present among 465 random rules', np.round(np.mean([len({(int(a[1] * I[a[0]] % P), int((b[1] - a[1] * I[a[0]] * b[0]) % P)) for a, b in zip(*rnd(g, 465))}) / 930 for _ in range(200)]), 3))
