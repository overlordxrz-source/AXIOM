"""FORESEE, see FORESEE.md: can the learner tell beforehand where its own memory will help? Reads LIVE1's raw outcomes in DIR, runs no engine.  foresee.py DIR"""
import sys; sys.argv, A = [sys.argv[0]], sys.argv[1:]; sys.path.insert(0, 'experiments/loop3'); from live1 import *
d = A[0]; out = []; say = lambda s='': (out.append(s), print(s, flush=True)); COL = ('N', 'X', 'L1', 'L2', 'B2', 'X2', 'M2'); C = {a: j for j, a in enumerate(COL)}; Y, V, X, FI, SW, USE = [], [], [], [], [], []
for G in (0, 1, 2):
    Q, blk = problems(G); M, _ = similar(Q); b = bundles(d, G); r = {}; [r.update(read(f'{d}/out{k}_{G}')) for k in (1, 2, 3)]
    y = np.array([[float(r[int(i), a][0]) if (int(i), a) in r else np.nan for a in COL] for i in Q]); assert not np.isnan(y[:, :4]).any()
    st = lambda arm, z: np.array([p for p, i in enumerate(Q) if blk[p] == z and r[int(i), arm][0] and any(f in b[int(i), arm] for f in r[int(i), arm][1])], int)
    s1, s2 = [st('N', z) for z in range(3)], [st('L1', z) for z in range(3)]; v1, v2 = np.zeros(len(Q)), np.zeros(len(Q))   # nearness of the nearest remembered problem, in round 2 and in round 3
    for z in range(3): m = blk == z; v1[m] = M[np.ix_(m, s1[(z - 1) % 3])].max(1); v2[m] = M[np.ix_(m, np.r_[s1[(z - 2) % 3], s2[(z - 1) % 3]])].max(1)
    sw = np.zeros(len(Q)); use = np.zeros(len(Q), bool)
    for z in range(3):   # the switch of block z: smallest nearness c that did best on the stream's previous block, met one round earlier with and without memory
        w = blk == (z - 1) % 3; e = y[w, C['L1']] - y[w, 0]; cs = np.r_[0, np.quantile(v1[w], np.arange(1, 10) / 10), 9]; c = cs[int(np.argmax([e[v1[w] >= c].sum() for c in cs]))]; m = blk == z; use[m] = v2[m] >= c; sw[m] = np.where(use[m], y[m, C['L2']], y[m, 0])
    Y.append(y); V.append(v2); X.append((np.argsort(np.argsort(v2, kind='stable'), kind='stable') + .5) / len(Q)); FI += [(G, int(MOD[i])) for i in Q]; SW.append(sw); USE.append(use)
    say(f'{FN[G]}: {len(Q)} problems; nearness by fifths ' + ' '.join(f'{v:.2f}' for v in np.quantile(v2, [.1, .3, .5, .7, .9])) + f'; the switch uses memory on {use.mean():.0%}')
Y, V, X, FI, SW, USE = np.concatenate(Y), np.concatenate(V), np.concatenate(X), np.array(FI), np.concatenate(SW), np.concatenate(USE); u, k = np.unique(FI[:, 0] * 10 ** 6 + FI[:, 1], return_inverse=True); uf = u // 10 ** 6; g = np.random.default_rng(2)
W = np.concatenate([np.stack([np.bincount(row, minlength=(uf == f).sum()) for row in g.integers(0, (uf == f).sum(), (4000, (uf == f).sum()))]) for f in range(3)], 1).astype(float)   # how often each file is drawn
def show(name, c, v, tag): lo, hi = np.percentile(v, [2.5, 97.5]); say(f'   {name} {tag}: {c:+.2f} per 100 [{lo:+.2f}, {hi:+.2f}]'); return c, lo, hi
def mean(name, e, sel=True, tag='pooled'):
    m = ~np.isnan(e) & sel; E, N = np.bincount(k, np.where(m, e, 0), len(u)), np.bincount(k, m.astype(float), len(u)); return show(name, 100 * E.sum() / N.sum(), 100 * W @ E / np.maximum(W @ N, 1), tag)
def slope(name, e, sel=True, tag='pooled'):   # difference between nearest and farthest end: line through e over the rank of nearness, own level per field
    m = ~np.isnan(e) & sel; q = lambda t: np.bincount(k, np.where(m, t, 0), len(u)); s = [q(t) for t in (np.ones(len(X)), X, X * X, e, e * X)]
    def fit(w): T = [[w[:, uf == f] @ t[uf == f] for t in s] for f in range(3)]; return sum(t[4] - t[1] * t[3] / np.maximum(t[0], 1) for t in T) / np.maximum(sum(t[2] - t[1] ** 2 / np.maximum(t[0], 1) for t in T), 1e-9)
    return show(name, 100 * fit(np.ones((1, len(u))))[0], 100 * fit(W), tag)
c = lambda a, b: Y[:, C[a]] - Y[:, C[b]]; F = lambda f, e, n, t: [f(n, e, FI[:, 0] == j, tag=FN[j]) for j in range(3)]
say('1. IS IT SEEN? difference between the nearest and the farthest end'); a = slope('L2 - N', c('L2', 'N')); F(slope, c('L2', 'N'), 'L2 - N', 0); a2 = slope('L2 - X', c('L2', 'X')); slope('X - N (no memory in it)', c('X', 'N'))
q = np.minimum((X * 5).astype(int), 4); [mean('L2 - N', c('L2', 'N'), q == j, tag=f'fifth {j + 1} of 5, 5 = nearest') for j in range(5)]
say('2. DOES ACTING ON IT SAVE ANYTHING? the switch'); b1 = mean('switch - always memory', SW - Y[:, C['L2']]); F(mean, SW - Y[:, C['L2']], 'switch - always memory', 0); b2 = mean('switch - never memory', SW - Y[:, 0]); share = np.array([USE[FI[:, 0] == f].mean() for f in range(3)])[FI[:, 0]]; mean('switch - random gate of the same size', SW - share * Y[:, C['L2']] - (1 - share) * Y[:, 0]); e = c('L2', 'N'); say(f'   memory wins {int((e > 0).sum())} and loses {int((e < 0).sum())} of {len(e)}: perfect foresight would add {100 * (e < 0).mean():.2f} per 100 to always using it')
say('3. WHERE IS A SECOND TRY WITH MEMORY WORTH ITS PRICE? problems N failed, ranked by nearness'); d1 = slope('M2 - B2', c('M2', 'B2')); d2 = slope('M2 - X2', c('M2', 'X2')); F(slope, c('M2', 'B2'), 'M2 - B2', 0); t = ~np.isnan(Y[:, C['M2']])
for a_ in ('M2', 'X2', 'B2'): v = Y[t, C[a_]]; near = X[t] >= np.median(X[t]); say(f'   {a_}: closes {int(v.sum())} of {len(v)}; the nearest half of the problems holds {v[near].sum() / max(v.sum(), 1):.0%} of them')
say(); say('OUTCOME'); say('1. ' + ('SEEN BEFOREHAND, AND IT IS ABOUT MEMORY' if a[1] > 0 and a2[1] > 0 else 'SEEN, BUT IT FORETELLS A SECOND ORDER WITHOUT MEMORY AS WELL' if a[1] > 0 else 'NOT SHOWN')); say('2. ' + ('ACTING ON IT PAYS' if b1[1] > 0 and b2[1] > 0 else 'ACTING ON IT COSTS' if b1[2] < 0 or b2[2] < 0 else 'NO SAVING SHOWN')); say('3. ' + ('NEARNESS TELLS WHERE A SECOND TRY WITH MEMORY PAYS' if d1[1] > 0 and d2[1] > 0 else 'NOT SHOWN')); open(f'{d}/foresee.txt', 'w').write('\n'.join(out) + '\n')
