"""Adds to pairs2.py, same machines: does MORE OF ONE SOURCE do as well as the pair? 'Exits at three places' = exits from all states here, one cell and two cells further in (rule 10, depth 3, no cell read); last 5 cells. pairs3.py part of | read"""
import sys, glob, numpy as np; sys.path.insert(0, 'experiments/never'); import never as N, synth as Y
R3 = ((10, 2), (10, 3), (3, 5), (3, 6))
if sys.argv[1] != 'read':
    part, of = int(sys.argv[1]), int(sys.argv[2]); L = np.load('scratch/never/left7.npz'); H = np.where(L['need'] == 99)[0]; z = np.load('scratch/never/count2/count2_5_1.npz'); I = np.random.default_rng(77).permutation(np.where((z['need'] >= 5) & (z['need'] <= 7))[0])[:700]
    for nm, M in (('hard', L['m'][H]), ('open', z['m'][I])):
        for i in range(part, len(M), of):
            T = (np.ascontiguousarray(M[i], np.int8), np.ascontiguousarray(N.mirror(M[i]), np.int8)); c = np.zeros(1, np.int64); o, s = np.zeros(4, int), np.zeros(4, int)
            for t in T:
                for j, r in enumerate(R3): d = Y.make(t, *r, c); o[j] |= Y.ok(t, d); s[j] += len(d) // 2
            print('Q', nm, i, *o, *s)
else:
    P = {(x[1], int(x[2])): list(map(int, x[4:])) for f in glob.glob('scratch/never/p2_[0-4].txt') for x in [l.split() for l in open(f)] if x[0] == 'P'}; Q = {(x[1], int(x[2])): list(map(int, x[3:])) for f in glob.glob('scratch/never/p3_[0-4].txt') for x in [l.split() for l in open(f)] if x[0] == 'Q'}
    for nm in ('hard', 'open'):
        for j, k in ((0, 3), (1, 4)):
            K = [a for a in P if a[0] == nm and P[a][0] == 0 and P[a][1 + j] == 0]; p, q = np.array([P[a] for a in K]), np.array([Q[a] for a in K]); bl = p[:, 6 + 6 * j:12 + 6 * j].sum(0).mean(); a = p[:, 4 + j]
            print(f'{nm}, both exits and last {k} cells fail on {len(K)}: pair {a.sum()} (median classes {np.median(p[:, 18 + 2 * j]):.0f}), blind {bl:.1f} | one source, more of it: exits at 2 places {q[:, 0].sum()} ({np.median(q[:, 4]):.0f}), at 3 places {q[:, 1].sum()} ({np.median(q[:, 5]):.0f}), last 5 cells {q[:, 2].sum()} ({np.median(q[:, 6]):.0f}), last 6 {q[:, 3].sum()} ({np.median(q[:, 7]):.0f}) | proved by the pair and by none of these four: {int((a.astype(bool) & ~q[:, :4].any(1)).sum())}')
