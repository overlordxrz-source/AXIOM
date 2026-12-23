"""Left 7 (exploratory, 23 December 2026): who is left when nothing cheap works? Held-out machines that (1) no stored automaton, (2) no 'last k symbols' (k up to 8) and (3) no automaton with up to 4 classes proves. Split by what is known about them. Also: how much longer must the plain run be before a stop would have been seen? And how near is the nearest stored automaton (number of its moves to change)?"""
import sys, time, numpy as np, collections; sys.path.insert(0, 'experiments/never'); import never as N
t0 = time.time(); say = lambda *a: print(*a, f'[{time.time() - t0:.0f}s]', flush=True); H, br, need, d, res = [], [], [], [], []; got = set()
for f in sys.argv[1:]:
    z = np.load(f); new = ~np.isin(z['branch'], list(got)); [a.append(z[k][new]) for a, k in ((H, 'm'), (br, 'branch'), (need, 'need'), (d, 'd'), (res, 'res'))]; got |= set(z['branch'].tolist())
H, br, need, d, res = map(np.concatenate, (H, br, need, d, res)); u = np.random.default_rng(3).permutation(np.unique(br)); tr = np.isin(br, u[:len(u) // 2]); fill = lambda row, K: np.where(row[:2 * K] < 0, 0, row[:2 * K]).astype(np.uint8)
S = collections.Counter(tuple(fill(d[i], need[i]).tolist()) for i in np.where(tr & (need <= 7))[0]); by = collections.defaultdict(list); [by[len(a) // 2].append(a) for a in S]
def open_after(I, store=True):
    op = np.ones(len(I), bool)
    for A in ([N.suffix(k)[None] for k in range(1, 9)] + ([np.array(by[k][a:a + 200], np.uint8) for k in by for a in range(0, len(by[k]), 200)] if store else [])):
        for sd in (0, 1):
            w = np.where(op)[0]
            if len(w): op[w[N.check(H[I[w]], A, sd)[0].any(1)]] = False
    return op
I = np.where(~tr & (need >= 5))[0]; L = I[open_after(I)]; J = np.where(tr & (need >= 5))[0]; LT = J[open_after(J, False)]; say('held out, need 5 or more:', len(I), '| left:', len(L), 'in', len(set(br[L].tolist())), 'branches | training machines left by last k symbols alone:', len(LT))
kind = lambda I: dict(collections.Counter(['needs ' + str(q) if q < 99 else 'none up to 7 (exhausted)' if r == 0 else 'budget ran out' for q, r in zip(need[I], res[I][:, 0])])); say('left, by kind:', kind(L)); say('training left, by kind:', kind(LT))
A = {k: np.array(v, np.uint8) for k, v in by.items()}; same = [(tuple(fill(d[i], need[i]).tolist()), need[i]) for i in L if need[i] < 99]; dist = [int((A[k] != np.array(a)).sum(1).min()) for a, k in same]; rng = np.random.default_rng(0)
R = {k: (lambda D: D[rng.permutation(len(D))[:len(by[k])]])(N.automata(k)) for k in (5, 6)}; say('moves to change in the nearest stored automaton of the same size:', dict(sorted(collections.Counter(dist).items())), '| in the nearest of equally many random automata (5, 6 classes):', dict(sorted(collections.Counter(int((R[k] != np.array(a)).sum(1).min()) for a, k in same if k in R).items())), '| same for stored (5, 6):', dict(sorted(collections.Counter(int((A[k] != np.array(a)).sum(1).min()) for a, k in same if k in R).items())))
np.savez_compressed('scratch/never/left7.npz', m=H[L], branch=br[L], need=need[L], res=res[L], d=d[L], mt=H[LT], brt=br[LT], needt=need[LT], rest=res[LT], dt=d[LT])
