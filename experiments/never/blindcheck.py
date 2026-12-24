"""Checks on blindcost.py: (1) every proof found with 110 classes again by the separate sparse checker of react32.cpp; (2) all 172 stopping machines with 110 classes at the full budget; (3) after the fact: 180 and 250 classes. blindcheck.py part of | read"""
import sys, glob, time, numpy as np; sys.path.insert(0, 'experiments/never'); import never as N, rungs as X, blindcost as B
def find(m, K, g):
    T = (np.ascontiguousarray(m, np.int8), N.mirror(m)); c = n = 0
    while c < B.BUD:
        d = B.blind(K, g); ok, mv = N.closure(T[n % 2], d); c += mv + len(d); n += 1
        if ok == 1: return c, T[n % 2 - 1], d
    return -c, None, None
if sys.argv[1] != 'read':
    part, of = int(sys.argv[1]), int(sys.argv[2]); z = np.load('scratch/never/left7.npz'); m, k, _ = N.sample(5, 3000, 7, 600000); t0 = time.time()
    for i in np.where(z['need'] == 99)[0][part::of]:
        c, t, d = find(z['m'][i], 110, np.random.default_rng([int(i), 110])); e = d.astype(np.int32) if c > 0 else None; print('P', i, c, X.R.check32(X.p(t), 5, X.p(e), len(e) // 2, 10 ** 8) if c > 0 else -9, find(z['m'][i], 180, np.random.default_rng([int(i), 180]))[0], find(z['m'][i], 250, np.random.default_rng([int(i), 250]))[0], N.stops(z['m'][i], 10 ** 6))
    for j, x in enumerate(m[k > 25][part::of]): print('T', find(x, 110, np.random.default_rng(j))[0])
    print(f'# {time.time() - t0:.0f}s')
else:
    r = [l.split() for f in sorted(glob.glob('scratch/never/bk_[0-4].txt')) for l in open(f)]; A = np.array([list(map(int, x[1:])) for x in r if x[0] == 'P']); t = [int(x[1]) for x in r if x[0] == 'T']; ok = A[:, 1] > 0
    print(f'proofs found with 110 classes: {ok.sum()} of {len(A)}, confirmed by the separate checker: {(A[ok, 2] == 1).sum()}, machines that stop within a million steps: {(A[:, 5] >= 0).sum()} | stopping machines tried with 110 classes: {len(t)}, wrongly proved: {sum(x > 0 for x in t)}')
    g, b = np.load('scratch/never/gate1_left.npz'), np.load('scratch/never/gate1b_left.npz'); o = np.load('scratch/never/k0_left.npz')['o']; w = np.where(g['by'] < 0)[0]; bl = dict(zip(w.tolist(), zip((b['by'] >= 0).tolist(), b['cost'].tolist()))); I = [j for j, i in enumerate(A[:, 0]) if i in bl]; print(f'hard machines that windows leave: {len(I)} | repeated blocks prove {sum(bl[A[j, 0]][0] for j in I)} at mean cost {np.mean([bl[A[j, 0]][1] for j in I]):.0f}; reaction rule {sum(o[A[j, 0], 0] >= 0 for j in I)} at {np.mean([o[A[j, 0], 3] for j in I]):.0f}; random 110 {ok[I].sum()} at {np.abs(A[I, 1]).mean():.0f}')
    for c, K in ((1, 110), (3, 180), (4, 250)): x = np.where(A[:, c] > 0, A[:, c], np.inf); print(f'random {K} classes, proved within 10,000 / 30,000 / 100,000 / 1,000,000 moves:', [int((x <= q).sum()) for q in (10 ** 4, 3 * 10 ** 4, 10 ** 5, 10 ** 6)])
