"""Own check of REVIEW_LIMIT_AND_RANDOM item 4: do descriptions that worked on other branches, or slightly changed copies of them, prove hard machines cheaper than fresh random ones? 110 classes, every move charged, learning shown apart. redraw.py collect|test part of | read"""
import sys, glob, pickle, numpy as np; sys.path.insert(0, 'experiments/never'); import never as N, blindcost as B
z = np.load('scratch/never/left7.npz'); I = np.where(z['need'] == 99)[0]; br = z['branch'][I]; K, CAP = 110, 100000; ARMS = ('fresh random', 'stored successes', 'success with 10% redrawn', 'success with arrows shuffled')
two = lambda x: (np.ascontiguousarray(x, np.int8), np.ascontiguousarray(N.mirror(x), np.int8))
if sys.argv[1] == 'collect':
    part, of = int(sys.argv[2]), int(sys.argv[3]); out = []
    for j in range(part, len(I), of):
        T, g, c, n = two(z['m'][I[j]]), np.random.default_rng([91, j]), 0, 0
        while c < 300000:
            d = B.blind(K, g); ok, mv = N.closure(T[n % 2], d); c += mv + len(d); n += 1
            if ok == 1: out.append((j, d)); break
        out.append((j, c))
    pickle.dump(out, open(f'scratch/never/rd_{part}.pkl', 'wb'))
elif sys.argv[1] == 'test':
    part, of = int(sys.argv[2]), int(sys.argv[3]); al = [x for i in range(of) for x in pickle.load(open(f'scratch/never/rd_{i}.pkl', 'rb'))]; S = {j: d for j, d in al if not np.isscalar(d)}; C = {j: d for j, d in al if np.isscalar(d)}
    for sp in range(2):
        u = np.random.default_rng([7, sp]).permutation(np.unique(br)); half = np.isin(br, u[::2])
        for side in (0, 1):
            st = [S[j] for j in sorted(S) if half[j] == bool(side)]; te = [j for j in range(len(I)) if half[j] != bool(side)]; print('L', sp, side, sum(int(C[j]) for j in C if half[j] == bool(side)), len(st)) if part == 0 else 0
            for j in te[part::of]:
                res = []
                for a in range(4):
                    g = np.random.default_rng([3, sp, side, j, a]); T = two(z['m'][I[j]]); c = n = 0; got = CAP; order = g.permutation(len(st))
                    while c < CAP:
                        if a == 0: d = B.blind(K, g)
                        else:
                            d = st[order[n // 2 % len(st)] if a == 1 else g.integers(len(st))].copy()
                            if a == 1 and n >= 2 * len(st): d = B.blind(K, g)
                            if a == 2: h = g.random(len(d)) < .1; d[h] = g.integers(0, len(d) // 2, h.sum())
                            if a == 3: d = d[g.permutation(len(d))]
                        ok, mv = N.closure(T[n % 2], np.ascontiguousarray(d, np.uint8)); c += mv + len(d); n += 1
                        if ok == 1: got = min(c, CAP); break
                    res.append(got)
                print('D', sp, j, int(br[j]), *res)
else:
    r = [l.split() for f in glob.glob('scratch/never/rt_[0-4].txt') for l in open(f)]; A = np.array([list(map(int, x[1:])) for x in r if x[0] == 'D']); print('learning moves per split half:', [int(x[3]) for x in r if x[0] == 'L'], 'stored successes:', [int(x[4]) for x in r if x[0] == 'L']); u = [np.where(A[:, 2] == b)[0] for b in np.unique(A[:, 2])]; w = np.random.default_rng(0); bs = [np.concatenate([u[a] for a in w.integers(0, len(u), len(u))]) for _ in range(3000)]
    for lim in (10000, 99999):
        for a in range(4): y = (A[:, 3 + a] <= lim).astype(float); d = y - (A[:, 3] <= lim); q = [d[t].mean() for t in bs]; print(f'within {lim}: {ARMS[a]}: {int(y.sum())} of {len(A)}, minus fresh {100 * d.mean():+.1f} [{100 * np.percentile(q, 2.5):.1f}, {100 * np.percentile(q, 97.5):.1f}] per 100 | moves: median {np.median(A[:, 3 + a]):.0f}, mean (capped) {A[:, 3 + a].mean():.0f}')
