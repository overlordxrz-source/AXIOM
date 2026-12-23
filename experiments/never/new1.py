"""New 1 (exploratory, 23 December 2026): machines that NO stored automaton proves. Do products of two stored automata prove them, and how do blind partners of the same size do?"""
import sys, time, numpy as np, collections; sys.path.insert(0, 'experiments/never'); import never as N
z = np.load(sys.argv[1]); H, br, need, d, r, cost = z['m'], z['branch'], z['need'], z['d'], z['res'], z['cost']; t0 = time.time(); say = lambda *a: print(*a, f'[{time.time() - t0:.0f}s]', flush=True); rng = np.random.default_rng(7)
u = np.random.default_rng(3).permutation(np.unique(br)); A = set(u[:len(u) // 2].tolist()); tr = np.array([b in A for b in br]); fill = lambda row, K: np.where(row[:2 * K] < 0, 0, row[:2 * K]).astype(np.uint8)
c = collections.Counter(tuple(fill(d[i], need[i]).tolist()) for i in np.where(tr & (need <= 7))[0]); S = [k for k, _ in c.most_common()]
def many(mach, L_):   # ok matrix, both sides
    ok = np.zeros((len(mach), len(L_)), bool); by = collections.defaultdict(list)
    for j, a in enumerate(L_): by[len(a) // 2].append(j)
    for k, js in by.items():
        D = np.array([L_[j] for j in js], np.uint8)
        for sd in (0, 1): ok[:, js] |= N.check(mach, D, sd)[0].astype(bool)
    return ok
te = np.where(~tr & (need >= 4) & ((need <= 7) | (need == 99)))[0]; ok = many(H[te], S); new = te[~ok.any(1)]; say('held-out machines with need >= 4:', len(te), 'not proved by any of the', len(S), 'stored automata:', {int(k): int(v) for k, v in zip(*np.unique(need[new], return_counts=True))})
small = [s for s in S if 2 <= len(s) // 2 <= 4]; say('stored automata with 2 to 4 classes', len(small)); top = small[:40]
def products(P):
    out = {}
    for i in range(len(P)):
        for j in range(i): p = tuple(N.product(P[i], P[j]).tolist()); out.setdefault(p, None)
    return [p for p in out if len(p) // 2 <= 16]
Pr = products(top); say('products of two of the 40 most frequent, at most 16 classes:', len(Pr), 'sizes', dict(collections.Counter(len(p) // 2 for p in Pr)))
sizes = [len(s) // 2 for s in top]; al = {k: N.automata(k) for k in (2, 3, 4)}
def blind(): return [tuple(al[k][rng.integers(len(al[k]))].tolist()) for k in sizes]
allk = [tuple(a.tolist()) for k in (2, 3, 4) for a in al[k]]
for name, L_ in (('products of stored', Pr), ('products of blind partners, same sizes (1)', products(blind())), ('products of blind partners, same sizes (2)', products(blind()))):
    o = many(H[new], L_); say(f'{name}: {len(L_)} automata; proved by need', {int(q): f'{o[need[new] == q].any(1).mean():.2f} of {(need[new] == q).sum()}' for q in np.unique(need[new])}, '| overall', round(float(o.any(1).mean()), 3), '| mean number of valid ones', round(float(o.sum(1).mean()), 2))
for k in (2, 3, 4, 5, 6, 7): o = many(H[new], [tuple(N.suffix(k).tolist())]); say(f'last {k} symbols: proves', round(float(o.any(1).mean()), 3))
