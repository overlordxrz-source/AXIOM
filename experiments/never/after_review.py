"""Own check of the review's new figures (REVIEW_NEVER_AND_KINDS.md). after_review.py levels | eight | store   (own code, not the reviewer's)"""
import sys, ctypes, time, collections, itertools, numpy as np; sys.path.insert(0, 'experiments/never'); import never as N
t0 = time.time(); F = N.L.lazy; F.argtypes = [N.P(np.int8), ctypes.c_int, ctypes.c_int, ctypes.c_int, ctypes.c_int, ctypes.c_long, N.P(np.int8), N.P(np.int64)]; F.restype = ctypes.c_int
def one(tr, K, bud): st = np.zeros(2, np.int64); r = F(tr, 5, K, 2, 1, bud, np.full(32, -1, np.int8), st); return r, int(st[0])
FI = ['scratch/never/count2/count2_5_1.npz', 'scratch/never/count2b/count2_5_2.npz']; H, br, need, d = [], [], [], []; got = set()
for f in FI: z = np.load(f); new = ~np.isin(z['branch'], list(got)); [a.append(z[k][new]) for a, k in ((H, 'm'), (br, 'branch'), (need, 'need'), (d, 'd'))]; got |= set(z['branch'].tolist())
H, br, need, d = map(np.concatenate, (H, br, need, d)); ub = np.random.default_rng(3).permutation(np.unique(br)); half = ub[:len(ub) // 2]; tr = np.isin(br, half); fill = lambda row, K: np.where(row[:2 * K] < 0, 0, row[:2 * K]).astype(np.uint8)
def hit(I, branches):
    S = {tuple(fill(d[i], need[i]).tolist()) for i in np.where(np.isin(br, branches) & (need <= 7))[0]}; by = collections.defaultdict(list); [by[len(a) // 2].append(a) for a in S]; op = np.ones(len(I), bool)
    for k in by:
        for sd in (0, 1):
            for a in range(0, len(by[k]), 200):
                w = np.where(op)[0]
                if len(w): op[w[N.check(H[I[w]], np.array(by[k][a:a + 200], np.uint8), sd)[0].any(1)]] = False
    return ~op, len(S)
if sys.argv[1] == 'store':
    for nb in (50, 200, len(half)):
        out = []
        for q in (5, 6, 7): I = np.where(~tr & (need == q))[0]; h, ns = hit(I, half[:nb]); out.append(round(float(h.mean()), 3))
        print(f'store from {nb} branches ({ns} automata): proves of held-out machines needing 5 / 6 / 7 classes', out)
if sys.argv[1] == 'eight':
    z = np.load('scratch/never/left7.npz'); m = z['m'][z['need'] == 99]; code = z['res'][z['need'] == 99][:, 0]; part, of = int(sys.argv[2]), int(sys.argv[3]); r7, r8, c8 = [], [], []
    for a in range(part, len(m), of):
        t = [np.ascontiguousarray(m[a], np.int8), N.mirror(m[a])]
        if code[a] == -1: x = [one(s, K, 4 * 10 ** 7)[0] for K in (5, 6, 7) for s in t]; r7.append(1 if 1 in x else -1 if -1 in x else 0)
        else: r7.append(0)
        if r7[-1] == 0:
            c = 0; g = 0
            for s in t:
                r, mv = one(s, 8, 5 * 10 ** 7); c += mv
                if r: g = r; break
            r8.append(g); c8.append(c)
    print('codes up to 7 (0 none, 1 found, -1 budget):', dict(collections.Counter(r7)), '| at 8:', dict(collections.Counter(r8)), 'moves: median', int(np.median(c8)), 'mean', int(np.mean(c8)))
if sys.argv[1] == 'levels':
    te = np.where(~tr & (need >= 4) & (need <= 7))[0]; te = te[~hit(te, half)[0]]; T = np.random.default_rng(6).permutation(np.where(tr & (need >= 4) & (need <= 7))[0])[:700]; BUD = 3 * 10 ** 6
    def tab(I):
        R, C = np.zeros((len(I), 8, 2), int), np.zeros((len(I), 8, 2))
        for a, i in enumerate(I):
            t = [np.ascontiguousarray(H[i], np.int8), N.mirror(H[i])]
            for K in range(1, 8):
                for s in (0, 1): R[a, K, s], C[a, K, s] = one(t[s], K, BUD)
        return R, C
    def bill(R, C, levels, step):
        out = np.zeros(len(R))
        for a in range(len(R)):
            for K in levels:
                r, c = R[a, K], C[a, K]; ok = [s for s in (0, 1) if r[s] == 1]
                if step:
                    if ok: m = min(c[s] for s in ok); s = [s for s in ok if c[s] == m][0]; out[a] += m + min(m, c[1 - s]); break
                    out[a] += c.sum()
                else:
                    if r[0] == 1: out[a] += c[0]; break
                    out[a] += c.sum()
                    if r[1] == 1: break
        return out
    A, B = tab(T), tab(te); full = tuple(range(1, 8)); opt = [(l, s) for q in range(1, 8) for l in itertools.combinations(range(1, 8), q) if 7 in l for s in (0, 1)]; best = min(opt, key=lambda o: bill(*A, *o).mean()); base = bill(*B, full, 0); uu, k = np.unique(br[te], return_inverse=True); g = np.random.default_rng(2); W = np.stack([np.bincount(g.integers(0, len(uu), len(uu)), minlength=len(uu)) for _ in range(3000)]).astype(float)
    for nm, o in (('all levels, one side after the other', (full, 0)), ('all levels, both sides in step (no experience)', (full, 1)), (f'levels picked on training branches: {best}', best)): x = bill(*B, *o); v = (W @ np.bincount(k, x)) / (W @ np.bincount(k, base)); print(f'{nm}: mean {x.mean():.0f} = {x.mean() / base.mean():.2f} [{np.percentile(v, 2.5):.2f}, {np.percentile(v, 97.5):.2f}]')
print(f'[{time.time() - t0:.0f}s]')
