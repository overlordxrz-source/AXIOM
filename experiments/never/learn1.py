"""Count 3 (exploratory, 23 December 2026; prediction #30 in the ledger): does experience with OTHER machines make FINDING a new automaton cheaper?
Same search, only the order of its choices comes from a table learned on other branches. Tested on machines that no stored automaton proves. Controls: shuffled and reversed experience, easy machines only, learning curve.
learn1.py FILE [FILE..]   (outputs of count2.py)"""
import sys, time, numpy as np, collections; sys.path.insert(0, 'experiments/never'); import never as N, learn as L
t0 = time.time(); say = lambda *a: print(*a, f'[{time.time() - t0:.0f}s]', flush=True); H, br, need, d = [], [], [], []; got = set()
for f in sys.argv[1:]:
    z = np.load(f); new = ~np.isin(z['branch'], list(got)); H.append(z['m'][new]); br.append(z['branch'][new]); need.append(z['need'][new]); d.append(z['d'][new]); got |= set(z['branch'].tolist())
H, br, need, d = map(np.concatenate, (H, br, need, d)); u = np.random.default_rng(3).permutation(np.unique(br)); tr = np.isin(br, u[:len(u) // 2]); say('branches with machines', len(u), 'machines', len(H), 'training', int(tr.sum()))
fill = lambda row, K: np.where(row[:2 * K] < 0, 0, row[:2 * K]).astype(np.uint8); S = collections.Counter(tuple(fill(d[i], need[i]).tolist()) for i in np.where(tr & (need <= 7))[0]); by = collections.defaultdict(list); [by[len(a) // 2].append(a) for a in S]
te = np.where(~tr & (need >= 4) & (need <= 7))[0]; open_ = np.ones(len(te), bool)
for k in sorted(by):
    for sd in (0, 1):
        for a in range(0, len(by[k]), 200):
            w = np.where(open_)[0]
            if len(w): open_[w[N.check(H[te[w]], np.array(by[k][a:a + 200], np.uint8), sd)[0].any(1)]] = False
sets = {'new': te[open_], 'known': te[~open_]}; say('stored automata', len(S), '| held-out machines with need 4 to 7:', len(te), '| proved by none of them ("new"):', {int(q): int((need[sets['new']] == q).sum()) for q in (4, 5, 6, 7)}, 'in', len(set(br[sets['new']].tolist())), 'branches')
T = np.where(tr & (need >= 4) & (need <= 7))[0]; rng = np.random.default_rng(1); T = T[rng.permutation(len(T))[:4000]] if len(sys.argv) > 2 else T; sets['known'] = sets['known'][rng.permutation(len(sets['known']))[:2000]]
def logs(I, seed=11): r, c, _, g = L.search(H[I], mode=3, seed=seed, log=8_000_000, logfrom=3); return g, int(c[:, :2].sum())
def table(g, col, size):   # chance of success per move spent below the choice: the best order for a search that stops at the first success
    s, c = np.bincount(g[:, col], g[:, 3], size), np.bincount(g[:, col], g[:, 2], size); r = g[:, 3].sum() / max(g[:, 2].sum(), 1); return (s + .5) / (c + .5 / r)
fixed = {(vo, ko): L.search(H[T], order2=vo, korder=ko)[1][:, :2].sum(1).mean() for vo in (0, 1, 2) for ko in (0, 1)}; best = min(fixed, key=fixed.get); vo, ko = best; say('best fixed order on the training machines', best, {k: int(v) for k, v in fixed.items()})
g, spent = logs(T); say('training machines', len(T), 'choices logged', len(g), 'moves spent on training', spent); g2 = g.copy(); q = rng.permutation(len(g)); g2[:, 2:] = g[q, 2:]
A, B = table(g, 0, L.NA), table(g, 1, L.NB); easy, _ = logs(T[need[T] <= 5]); arms = {'fixed': dict(mode=0), 'random order': dict(mode=3, seed=99), 'A place in the automaton': dict(mode=1, sa=A), 'B relation to what is there': dict(mode=2, sb=B), 'B from machines needing 4 or 5 only': dict(mode=2, sb=table(easy, 1, L.NB)), 'A shuffled': dict(mode=1, sa=table(g2, 0, L.NA)), 'B shuffled': dict(mode=2, sb=table(g2, 1, L.NB)), 'A reversed': dict(mode=1, sa=-A), 'B reversed': dict(mode=2, sb=-B)}
for m in (10, 100, 1000):
    if m < len(T): arms[f'B from {m} machines'] = dict(mode=2, sb=table(logs(rng.permutation(T)[:m])[0], 1, L.NB))
for name, I in sets.items():
    uu, k = np.unique(br[I], return_inverse=True); W = np.stack([np.bincount(np.random.default_rng([9, b]).integers(0, len(uu), len(uu)), minlength=len(uu)) for b in range(2000)]).astype(float); base = None; say(f'--- {name}: {len(I)} machines')
    for a, kw in arms.items():
        r, c, _, _ = L.search(H[I], order2=vo, korder=ko, **kw); x = c[:, :2].sum(1).astype(float)
        if base is None: base, bc = x, c
        X, Y = np.bincount(k, x), np.bincount(k, base); b = (W @ X) / (W @ Y); lr = np.exp(np.mean(np.log(x / base))); print(f'   {a:36s} mean moves {x.mean():9.0f} = {x.sum() / base.sum():.2f} of fixed [{np.percentile(b, 2.5):.2f}, {np.percentile(b, 97.5):.2f}]; typical ratio {lr:.2f}; inside the deciding level {c[:, 1].sum() / bc[:, 1].sum():.2f}; not found in budget {(r[:, 0] != 1).sum()}', flush=True)
    print('   told the right first choices (nothing wasted in the level): at least', f'{bc[:, 0].sum() / base.sum():.2f} of fixed')
np.savez_compressed(f'scratch/never/learn1_{len(sys.argv) - 1}.npz', B=B, sB=np.bincount(g[:, 1], g[:, 3], L.NB), nB=np.bincount(g[:, 1], minlength=L.NB), cB=np.bincount(g[:, 1], g[:, 2], L.NB)); say('done')
