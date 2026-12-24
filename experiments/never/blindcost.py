"""How far do wholly random descriptions get at full cost? (exploratory; forecast #39 and stop rule fixed before the run). Each try: draw K classes at random (all reachable), charge 2K, run the unchanged checker, charge its moves; sides alternate; next try until the budget is spent. blindcost.py part of | read"""
import sys, time, glob, numpy as np; sys.path.insert(0, 'experiments/never'); import never as N
KS, BUD = (12, 20, 30, 45, 70, 110), 10 ** 6
def blind(K, g):
    while 1:
        d = g.integers(0, K, 2 * K); d[0] = 0; l = d.tolist(); s, st = {0}, [0]
        while st:
            a = st.pop()
            for b in l[2 * a:2 * a + 2]:
                if b not in s: s.add(b); st.append(b)
        if len(s) >= .7 * K:                                        # keep the reachable part only, renumbered; at least 70% of K
            r = {a: j for j, a in enumerate(sorted(s))}; return np.array([r[l[2 * a + b]] for a in sorted(s) for b in (0, 1)], np.uint8)
def run(m, K, g):
    T = (np.ascontiguousarray(m, np.int8), N.mirror(m)); c = n = 0
    while c < BUD:
        d = blind(K, g); ok, mv = N.closure(T[n % 2], d); c += mv + len(d); n += 1
        if ok == 1: return c, n
    return -c, n
if __name__ == '__main__':
    z = np.load('scratch/never/left7.npz'); I = np.where(z['need'] == 99)[0]
    if sys.argv[1] != 'read':
        t0 = time.time(); part, of = int(sys.argv[1]), int(sys.argv[2])
        for i in I[part::of]: print('C', i, *[x for K in KS for x in run(z['m'][i], K, np.random.default_rng([int(i), K]))], flush=True)
        m, k, _ = N.sample(5, 3000, 7, 600000); late = m[k > 25][part:60:of]; print('T', len(late), sum(run(x, 30, np.random.default_rng(j))[0] > 0 for j, x in enumerate(late))); print(f'# {time.time() - t0:.0f}s')
    else:
        r = [l.split() for f in sorted(glob.glob('scratch/never/bc_[0-9].txt')) for l in open(f)]; A = {int(x[1]): list(map(int, x[2:])) for x in r if x[0] == 'C'}; print('stopping machines tried', sum(int(x[1]) for x in r if x[0] == 'T'), 'wrongly proved', sum(int(x[2]) for x in r if x[0] == 'T'))
        i = np.array(sorted(A)); C = np.array([A[j][0::2] for j in i]); n = np.array([A[j][1::2] for j in i]); o = np.load('scratch/never/k0_left.npz')['o'][i]; br = z['branch'][i]; u = np.random.default_rng(0).permutation(np.unique(br)); h = np.isin(br, u[::2]); lad = np.where(o[:, 0] >= 0, o[:, 3], np.inf); print(len(i), 'hard machines in', len(u), 'branches | moves per try, mean:', dict(zip(KS, (np.abs(C).sum(0) / n.sum(0)).astype(int).tolist())))
        X = np.where(C > 0, C, np.inf); print('budget per machine | ladder of the reaction rule |', ' | '.join(f'random {K}' for K in KS))
        for b in (3000, 10000, 30000, 100000, 300000, 1000000): print(f'{b:9d} | {(lad <= b).sum()} |', ' | '.join(str(int(v)) for v in (X <= b).sum(0)))
        mean = o[:, 3].mean(); cost = lambda X, b: np.minimum(X, b).mean(); B = []       # budget per machine at which random spends, on average, what the ladder spends
        for j in range(len(KS)):
            lo, hi = 1., 1e6
            for _ in range(50): mid = (lo * hi) ** .5; lo, hi = (mid, hi) if cost(X[:, j], mid) < mean else (lo, mid)
            B.append(lo)
        got = X <= np.array(B); pick = [int(got[s].sum(0).argmax()) for s in (~h, h)]; v = np.where(h, got[:, pick[0]], got[:, pick[1]]); L = np.isfinite(lad); w = np.random.default_rng(1); q = []; bi = [np.where(br == x)[0] for x in np.unique(br)]
        for _ in range(4000): s = np.concatenate([bi[t] for t in w.integers(0, len(bi), len(bi))]); q.append(v[s].sum() / L[s].sum())
        print(f'equal mean cost {mean:.0f} moves per machine: ladder proves {L.sum()}, random {got.sum(0).tolist()}; size picked on the other half {[KS[p] for p in pick]}: {v.sum()} = {v.sum() / L.sum():.2f} of the ladder [{np.percentile(q, 2.5):.2f}, {np.percentile(q, 97.5):.2f}] | proved by random only {int((v & ~L).sum())}, by either {int((v | L).sum())}')
