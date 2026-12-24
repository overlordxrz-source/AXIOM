"""Own check of REVIEW_LIMIT_AND_RANDOM item 5: two failing descriptions combined, against blind products AT LEAST AS LARGE; hard machines and machines not selected against 'last k cells'. pairs2.py part of | read"""
import sys, glob, numpy as np; sys.path.insert(0, 'experiments/never'); import never as N, synth as Y
DR = 6
def grown(e, n, g):
    K = 2
    while 1:
        d = Y.prod(e, Y.blind(K, g))
        if len(d) // 2 >= n or K >= 60: return d
        K += 1
if sys.argv[1] != 'read':
    part, of = int(sys.argv[1]), int(sys.argv[2]); L = np.load('scratch/never/left7.npz'); H = np.where(L['need'] == 99)[0]; z = np.load('scratch/never/count2/count2_5_1.npz'); I = np.random.default_rng(77).permutation(np.where((z['need'] >= 5) & (z['need'] <= 7))[0])[:700]; print('#', sorted(z.files) if part == 0 else '')
    for nm, M, br in (('hard', L['m'][H], L['branch'][H]), ('open', z['m'][I], z['branch'][I])):
        for i in range(part, len(M), of):
            g = np.random.default_rng([5, i]); T = (np.ascontiguousarray(M[i], np.int8), np.ascontiguousarray(N.mirror(M[i]), np.int8)); c = np.zeros(1, np.int64); o = np.zeros(6 + 2 * DR, int); sz = np.zeros(4, int)
            for t in T:
                e, l3, l4, l5 = (Y.make(t, *r, c) for r in (Y.EX, Y.L3, Y.L4, (3, 5))); o[0] |= Y.ok(t, e); o[1] |= Y.ok(t, l3); o[2] |= Y.ok(t, l4); o[3] |= Y.ok(t, l5)
                if not len(e): continue
                for j, l in ((0, l3), (1, l4)):
                    q = Y.prod(e, l); o[4 + j] |= Y.ok(t, q); sz[2 * j] += len(q) // 2
                    for r in range(DR): b = grown(e, len(q) // 2, g); o[6 + j * DR + r] |= Y.ok(t, b); sz[2 * j + 1] += (len(b) // 2 if r == 0 else 0)
            print('P', nm, i, int(br[i]), *o, *sz, flush=True)
else:
    r = [l.split() for f in glob.glob('scratch/never/p2_[0-4].txt') for l in open(f) if l[0] == 'P']; w = np.random.default_rng(0)
    for nm in ('hard', 'open'):
        A = np.array([list(map(int, x[2:])) for x in r if x[1] == nm]); br, o, sz = A[:, 1], A[:, 2:8 + 2 * DR], A[:, 8 + 2 * DR:]
        for j, k in ((0, 3), (1, 4)):
            s = (o[:, 0] == 0) & (o[:, 1 + j] == 0); d = o[s, 4 + j] - o[s, 6 + j * DR:6 + (j + 1) * DR].mean(1); u = [np.where(br[s] == b)[0] for b in np.unique(br[s])]; q = []
            for _ in range(4000): t = np.concatenate([u[a] for a in w.integers(0, len(u), len(u))]); q.append(d[t].mean())
            print(f'{nm} ({len(A)} machines): both fail on {s.sum()} | exits x last {k} cells {o[s, 4 + j].sum()} | exits x blind, at least as large, mean of {DR}: {o[s, 6 + j * DR:6 + (j + 1) * DR].sum(0).mean():.1f} | difference per 100 {100 * d.mean():+.1f} [{100 * np.percentile(q, 2.5):.1f}, {100 * np.percentile(q, 97.5):.1f}] | last 5 cells alone {o[s, 3].sum()} | classes, both sides, median: product {np.median(sz[s, 2 * j]):.0f}, blind {np.median(sz[s, 2 * j + 1]):.0f}')
