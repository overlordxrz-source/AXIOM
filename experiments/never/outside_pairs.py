"""Own join for the outside review, part 4: pair (exits x last k cells) against 'exits asked at two places' machine by machine, from the stored rows of pairs2.py and pairs3.py. Nothing is recomputed on machines. python experiments/never/outside_pairs.py"""
import glob, numpy as np
from math import comb
R = lambda n, t: {(x[1], int(x[2])): list(map(int, x[3:])) for f in sorted(glob.glob(f'scratch/never/p{n}_*.txt')) for x in map(str.split, open(f)) if x and x[0] == t}
P, Q = R(2, 'P'), R(3, 'Q'); assert P.keys() == Q.keys(); print('machines joined', len(P)); g = np.random.default_rng(0)
for nm in ('open', 'hard'):
    for j, k in ((0, 3), (1, 4)):
        K = [a for a in P if a[0] == nm and not P[a][1] and not P[a][2 + j]]; br = np.array([P[a][0] for a in K]); a = np.array([P[x][5 + j] for x in K]); b = np.array([Q[x][0] for x in K]); sa = np.array([P[x][19 + 2 * j] for x in K]); sb = np.array([Q[x][4] for x in K])
        x, y = int((a > b).sum()), int((b > a).sum()); m = x + y; p = min(1, 2 * sum(comb(m, i) for i in range(min(x, y) + 1)) / 2 ** m); u = [np.where(br == z)[0] for z in np.unique(br)]; d = a - b; q = [d[np.concatenate([u[i] for i in g.integers(0, len(u), len(u))])].mean() * 100 for _ in range(4000)]
        eq = sa >= sb; print(f'{nm} last {k}: n {len(K)}, branches {len(u)} | only pair {x}, only two places {y}, both {int((a & b).sum())}, neither {int(((a | b) == 0).sum())} | difference per 100 {100 * d.mean():+.1f} [{np.percentile(q, 2.5):.1f}, {np.percentile(q, 97.5):.1f}], sign test p {p:.3f} | classes median {np.median(sa):.0f} / {np.median(sb):.0f}, pair smaller/equal/larger {(sa < sb).sum()}/{(sa == sb).sum()}/{(sa > sb).sum()} | where the pair is at least as large: only pair {int((a > b)[eq].sum())}, only two places {int((b > a)[eq].sum())} of {eq.sum()}')
k = [a for a in P if a[0] == 'open']; perm = g.permutation(len(k)); print('control, rows of the two files paired at random (open, last 4): only pair / only two places', *(lambda s: (sum(P[k[i]][6] > Q[k[perm[i]]][0] for i in s), sum(P[k[i]][6] < Q[k[perm[i]]][0] for i in s)))([i for i in range(len(k)) if not P[k[i]][1] and not P[k[i]][3]]))
