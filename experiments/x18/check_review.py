"""Own check of REVIEW_HELP_OR_HURT.md findings 3, 8 and 11 (written after reading it). check_review.py PLACES_PREFIX"""
import sys, numpy as np; sys.path.insert(0, 'experiments/x18'); import score
d = score.Data('results/X18/record.npz', sys.argv[1], 'clean' if len(sys.argv) < 3 else sys.argv[2]); st = d.ptr[:-1]
one = np.stack([np.maximum.reduceat(d.P[:, j], st) for j in range(3)], 1); T = lambda x: 2 ** x.mean()
for j, k in enumerate('CSL'): o = np.delete(one, j, 1).min(1); print(f'{k} alone: typical {T(one[:, j]):.0f}; at least 3x dearer than the better of the other two on {(one[:, j] - o >= np.log2(3)).mean():.1%}, 3x cheaper on {(o - one[:, j] >= np.log2(3)).mean():.1%}')
def run(cols, last, N=20, block=1):   # running score over the last `last` problems (or all), shares on a grid, same floor; own code
    k = len(cols); g = np.array([a for a in np.ndindex(*[N + 1] * k) if sum(a) == N]) / N; g = (g + .01) / (g + .01).sum(1, keepdims=True)
    G = np.stack([np.maximum.reduceat((d.P[:, cols] - np.log2(w)).min(1), st) for w in g], 1); c = np.vstack([np.zeros(len(g)), np.cumsum(G, 0)]); b = np.empty(d.n); eq = np.abs(g - 1 / k).sum(1).argmin()
    for t in range(d.n): u = t // block * block; a = 0 if last is None else max(0, u - last); b[t] = G[t, (c[u] - c[a]).argmin() if u >= 5 else eq]
    return b
R = {(n, l): run(c, l) for n, c in (('C,S,L', [0, 1, 2]), ('C,S', [0, 1])) for l in (30, None)}
for (n, l), b in R.items(): print(f'{n}, running score over {"all" if l is None else "last 30"}: typical {T(b):.1f}')
for l in (30, None): print(f'like for like, {"last 30" if l else "all"}: {1 - T(R["C,S,L", l]) / T(R["C,S", l]):.0%} fewer with L')
print('shares renewed only every 50 problems, as in score.py: C,S,L %.1f; C,S %.1f' % tuple(T(run(c, 30, block=50)) for c in ([0, 1, 2], [0, 1])))
print('without the first 1,633 problems (score.py scores 17,132 of 18,765): last 30, C,S,L %.1f; C,S %.1f; saving %.0f%%' % (T(R['C,S,L', 30][1633:]), T(R['C,S', 30][1633:]), 100 * (1 - T(R['C,S,L', 30][1633:]) / T(R['C,S', 30][1633:]))))
