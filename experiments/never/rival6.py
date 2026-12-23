"""Rival 6 (exploratory, 23 December 2026): the memory-free rival that count 3 left out. "Last k symbols" automata (k = 1..8, both sides) are read off no experience at all; every failed check is charged. Mixed with the search without memory (levels 1..7) in the best interleaving found on the training branches.
What is left for experience after that rival? 'new' = held out, proved by no stored automaton. Machines without a proof up to 7 classes are kept apart: 0 = exhausted (no such automaton exists), -1 = budget ran out."""
import sys, ctypes, time, itertools, numpy as np, collections; sys.path.insert(0, 'experiments/never'); import never as N
N.L.lazy.argtypes = [N.P(np.int8), ctypes.c_int, ctypes.c_int, ctypes.c_int, ctypes.c_int, ctypes.c_long, N.P(np.int8), N.P(np.int64)]; N.L.lazy.restype = ctypes.c_int; BUD = 3 * 10 ** 6
t0 = time.time(); say = lambda *a: print(*a, f'[{time.time() - t0:.0f}s]', flush=True); H, br, need, d, res = [], [], [], [], []; got = set()
for f in sys.argv[1:]:
    z = np.load(f); new = ~np.isin(z['branch'], list(got)); [a.append(z[k][new]) for a, k in ((H, 'm'), (br, 'branch'), (need, 'need'), (d, 'd'), (res, 'res'))]; got |= set(z['branch'].tolist())
H, br, need, d, res = map(np.concatenate, (H, br, need, d, res)); u = np.random.default_rng(3).permutation(np.unique(br)); tr = np.isin(br, u[:len(u) // 2]); rng = np.random.default_rng(6)
fill = lambda row, K: np.where(row[:2 * K] < 0, 0, row[:2 * K]).astype(np.uint8); by = collections.defaultdict(list); [by[len(a) // 2].append(a) for a in {tuple(fill(d[i], need[i]).tolist()) for i in np.where(tr & (need <= 7))[0]}]
def stored(I):
    op = np.ones(len(I), bool)
    for k in by:
        for sd in (0, 1):
            for a in range(0, len(by[k]), 200):
                w = np.where(op)[0]
                if len(w): op[w[N.check(H[I[w]], np.array(by[k][a:a + 200], np.uint8), sd)[0].any(1)]] = False
    return ~op
te = np.where(~tr & (need >= 4) & (need <= 7))[0]; s = stored(te); U = np.where(~tr & (need == 99))[0]; su = stored(U); sets = {'known': rng.permutation(te[s])[:1500], 'new': te[~s], 'no proof up to 7, stored none': U[~su]}; T = rng.permutation(np.where(tr & (need >= 4) & (need <= 7))[0])[:1500]
say({k: len(v) for k, v in sets.items()}, 'no proof up to 7:', {int(a): int(b) for a, b in zip(*np.unique(res[U][:, 0], return_counts=True))})
def costs(I, levels=True):
    C, O = np.zeros((len(I), 15)), np.zeros((len(I), 15), bool)
    for k in range(1, 9):
        o = np.zeros(len(I), bool)
        for sd in (0, 1): ok, mv = N.check(H[I], N.suffix(k)[None], sd); C[:, 6 + k] += np.where(o, 0, mv[:, 0]); o |= ok[:, 0] == 1
        O[:, 6 + k] = o
    if levels:
        for a, i in enumerate(I):
            t = [np.ascontiguousarray(H[i], np.int8), N.mirror(H[i])]
            for K in range(1, 8):
                st = np.zeros(2, np.int64)
                for sd in (0, 1):
                    if N.L.lazy(t[sd], 5, K, 2, 1, BUD, np.full(32, -1, np.int8), st) == 1: O[a, K - 1] = True; break
                C[a, K - 1] = st[0]
                if O[a, K - 1]: break
    return C, O
def bill(order, C, O): o = O[:, order]; c = np.cumsum(C[:, order], 1); f = np.where(o.any(1), o.argmax(1), len(order) - 1); return c[np.arange(len(C)), f], o.any(1)
CT, OT = costs(T); say('training costs'); best = (np.inf, None)
for kk in range(0, 9):
    for pos in itertools.combinations(range(7 + kk), kk):
        order, a, b = [], 0, 0
        for q in range(7 + kk):
            if b < kk and pos[b] == q: order.append(7 + b); b += 1
            else: order.append(a); a += 1
        m = bill(order, CT, OT)[0].mean()
        if m < best[0]: best = (m, order)
name = lambda o: ' '.join(f'L{q + 1}' if q < 7 else f's{q - 6}' for q in o); say('best interleaving on training (L = search level, s = last k symbols):', name(best[1]), int(best[0]), 'against search alone', int(bill(list(range(7)), CT, OT)[0].mean()))
for nm, I in sets.items():
    C, O = costs(I, nm[:2] != 'no'); print(f'--- {nm}: {len(I)} machines; proved by last k symbols, k up to 1..8: {[round(float(O[:, 7:8 + k].any(1).mean()), 3) for k in range(8)]}; mean moves of the whole ladder when it fails {C[~O[:, 7:].any(1), 7:].sum(1).mean():.0f}')
    if nm[:2] == 'no': continue
    a, b = bill(list(range(7)), C, O)[0], bill(best[1], C, O)[0]; l = ~O[:, 7:].any(1); print(f'   search alone {a.mean():.0f} moves; best interleaving {b.mean():.0f} ({b.sum() / a.sum():.2f}); left after the ladder {l.sum()}: by classes needed {dict(collections.Counter(need[I][l].tolist()))}, their cost with search alone {a[l].mean():.0f}, interleaved {b[l].mean():.0f}; the others {a[~l].mean():.0f} -> {b[~l].mean():.0f}')
say('done')
