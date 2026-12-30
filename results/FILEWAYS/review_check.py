"""Independent check of FILEWAYS (reviewer's own code; nothing imported from judge.py). Run from the repository root:
python results/FILEWAYS/review_check.py            figures, equal tries, build, lotteries
python results/FILEWAYS/review_check.py control    ten fresh shuffles of the control (16 random chunks of the 64 a file read, for speed)
python results/FILEWAYS/review_check.py control 64 A B   shuffles A to B-1 with all 64 chunks"""
import os, sys
for v in ('OPENBLAS_NUM_THREADS', 'OMP_NUM_THREADS', 'MKL_NUM_THREADS'): os.environ[v] = '4'
import itertools, time, numpy as np
t0 = time.time(); rng = np.random.default_rng(777)
z = [np.load(f'results/FILEWAYS/{n}.npz') for n in ('practice', 'test')]
field = np.concatenate([a['field'] for a in z]).astype(str); sha = np.concatenate([a['sha'] for a in z])
size = np.concatenate([a['size'] for a in z]).astype(float); desc = np.concatenate([a['desc'] for a in z]).astype(np.float32)
D = (size[:, :, 0] - size[:, :, 2]) * 8 / 4096; ok = D.mean(1) != 0
print('duplicate hashes over all files:', len(sha) - len(set(sha)), '| exact ties', (~ok).sum())
field, D, desc = field[ok], D[ok], desc[ok]; d = D.mean(1); ad = np.abs(d); truth = d > 0
test = sorted(set(z[1]['field'].astype(str))); every = sorted(set(field)); ids = {h: np.flatnonzero(field == h) for h in every}
NS = [0, 1, 2, 3, 4, 6, 8, 12, 16, 24, 32]; GR = NS[1:]; KS = [0, .25, .5, 1, 2, 4, 8, 16, 32]; KX = KS + [64, 128, 256, 512, 1e6]
R = 200; mean_over = lambda v, F: np.mean([v[ids[h]].mean() for h in F])
lead = {h: np.clip(d[ids[h]] / .1, -1, 1).mean() for h in every}; base = {g: np.mean([lead[h] for h in every if h != g]) for g in test}

# 1. key figures
pool = np.concatenate([ids[g] for g in test]); cut = np.quantile(ad[pool], .1); close = pool[ad[pool] <= cut]
usual = np.array([(base[field[i]] > 0) == truth[i] for i in pool], float); pos = {i: a for a, i in enumerate(pool)}
print('\nfield, n, share first way wins, closest-tenth files')
for g in test: print(f'  {g:13s}{len(ids[g]):5d} {np.mean(d[ids[g]] < 0):6.3f} {np.sum(field[close] == g):4d}')
uc = [usual[pos[i]] for i in close]; print(f'usual winner: closest tenth {np.mean(uc):.3f} (n {len(close)}); all, fields equal {np.mean([usual[[pos[i] for i in ids[g]]].mean() for g in test]):.3f}, files equal {usual.mean():.3f}')
print('practice fields, usual winner right:', {h: round(float(np.mean((np.mean([lead[q] for q in every if q != h]) > 0) == truth[ids[h]])), 2) for h in every if h not in test})
nt = [i for i in close if field[i] != 'tables']; print(f'closest files outside tables: n {len(nt)}, usual right {np.mean([usual[pos[i]] for i in nt]):.3f}')
print('loss x1000 of naming the usual winner:', round(1000 * np.mean([(ad[ids[g]] * (truth[ids[g]] != (base[g] > 0))).mean() for g in test]), 4))

# equal tries: my own draws; S[file, draw, n] = sum of n tries
draw = rng.integers(0, 64, (len(d), R, 32)); C = np.cumsum(np.take_along_axis(D[:, None, :], draw.reshape(len(d), 1, -1), 2).reshape(len(d), R, 32), 2)
S = np.stack([np.zeros((len(d), R))] + [C[:, :, n - 1] for n in GR], 2); del C, draw
def table(b, ks): return np.stack([ad[:, None] * ((S + k * .1 * b > 0) != truth[:, None, None]).mean(1) for k in ks], 2)       # file x n x k
def curves(ks):
    """per judged field: loss per file and n, weight k chosen on the other fields"""
    out, pick = {}, {}
    for g in test:
        G = [h for h in every if h != g]; t = table(base[g], ks); m = np.mean([t[ids[h]].mean(0) for h in G], 0); k = m.argmin(1); out[g] = t[:, range(len(NS)), k]; pick[g] = [ks[a] for a in k]
    return out, pick
L, K = curves(KS); LX, KXp = curves(KX)
avg = lambda L: np.array([L[g][ids[g]].mean(0) for g in test])
print('\nloss of equal tries x1000 by n', NS); T = avg(L); TX = avg(LX); show = lambda v: ' '.join(f'{1000 * a:7.3f}' for a in v)
print('  registered weights ', show(T.mean(0))); print('  weights not capped ', show(TX.mean(0)))
for a, g in enumerate(test): print(f'  {g:13s}', show(T[a]), '| k chosen', K[g][1:8], 'uncapped', KXp[g][1:8])
own = []                                                       # weight chosen on the judged field itself: is it the transfer that hurts?
for g in test: t = table(base[g], KS); own.append(t[ids[g]].mean(0).min(1))
print('  k chosen on judged field', show(np.mean(own, 0))); print('  share of the loss at 8 tries that is packs:', round(T[test.index('packs')][6] / T[:, 6].sum(), 3))
print('  training-field loss at each n (mean over judged fields):', show(np.mean([[mean_over(L[g][:, a], [h for h in every if h != g]) for a in range(11)] for g in test], 0)))

# 2. relation: 25 nearest neighbours, own code
def neighbours(X, Y, Q):
    m, s = X.mean(0), X.std(0) + 1e-6; X = (X - m) / s; xx = (X * X).sum(1); o = []
    for a in range(0, len(Q), 8192):
        q = (Q[a:a + 8192] - m) / s; o.append(Y[np.argpartition(xx - 2 * q @ X.T, 25, 1)[:, :25]].mean(1))
    return np.concatenate(o)
Y = np.c_[np.clip(d / .1, -1, 1), np.log(ad + .002)].astype(np.float32)
def closeness(X, g, r, m=64):
    """predictions for judged g, and for each training field from the others"""
    G = [h for h in every if h != g]
    def f(F, to):
        i = np.concatenate([r.choice(ids[h], 200) for h in F]); c = r.integers(0, 64, len(i)); return neighbours(X[i, c], Y[i], X[ids[to]][:, np.sort(r.permutation(64)[:m])].reshape(-1, X.shape[2])).reshape(len(ids[to]), m, 2)
    P = np.empty((len(d), m, 2), np.float32); P[ids[g]] = f(G, g)
    for h in G: P[ids[h]] = f([q for q in G if q != h], h)
    return P
combos = np.array(list(itertools.product(range(10), repeat=4))); grid = np.array(GR)
def allot(W, L, g, menu=None):
    """W: file x 4 shares of the closeness bins. Plan fixed on the other fields, at most 8 tries a file there"""
    G = [h for h in every if h != g]; share = np.array([mean_over(W[:, b], G) for b in range(4)]); cur = np.array([[mean_over(W[:, b] * L[g][:, a + 1], G) for a in range(10)] for b in range(4)])
    use = combos if menu is None else combos[np.isin(grid[combos], menu).all(1)]; use = use[(share * grid[use]).sum(1) <= 8 + 1e-9]
    p = use[sum(cur[b, use[:, b]] for b in range(4)).argmin()]; i = ids[g]; w = W[i]
    l, n = sum(w[:, b] * L[g][i, p[b] + 1] for b in range(4)), w @ grid[p]; return l.mean(), n.mean(), grid[p].tolist(), l, n
def bins(P, g, r):
    G = [h for h in every if h != g]; q = np.quantile(np.concatenate([r.choice(P[ids[h], :, 1].ravel(), 400) for h in G]), [.25, .5, .75]); b = np.digitize(P[:, :, 1], q); return np.stack([(b == j).mean(1) for j in range(4)], 1)
def report(tag, res, T):
    l, n = np.mean([x[0] for x in res]), np.mean([x[1] for x in res]); per = [1000 * (np.interp(x[1], NS, T[a]) - x[0]) / 8 for a, x in enumerate(res)]
    print(f'{tag:34s} tries {n:5.2f} loss {1000 * l:6.3f} equal {1000 * np.interp(n, NS, T.mean(0)):6.3f} saves {1 - l / np.interp(n, NS, T.mean(0)):6.3f} | own-field tries: saves {np.sum(per) / 1000 / np.mean([np.interp(x[1], NS, T[a]) for a, x in enumerate(res)]):6.3f}')
def interval(res, L, r, m=1000):
    """fields fixed, files redrawn: saving against equal tries at the same average number"""
    o = []
    for _ in range(m):
        j = [r.integers(0, len(ids[g]), len(ids[g])) for g in test]; l = np.mean([x[3][i].mean() for x, i in zip(res, j)]); n = np.mean([x[4][i].mean() for x, i in zip(res, j)])
        o.append(1 - l / np.interp(n, NS, np.mean([L[g][ids[g][i]].mean(0) for g, i in zip(test, j)], 0)))
    return np.quantile(o, [.025, .975])
B = desc[:, :, 10:]; LOW = [4, 6, 8, 12, 16, 24, 32]
if sys.argv[1:2] == ['control']:
    M, a0, a1 = [int(v) for v in sys.argv[2:5]] or [16, 0, 10]
    print('\nfresh shuffles: saving [95%, fields fixed]; correlation over training fields of predicted with true closeness; the same after taking each field\'s own mean out of the predictions; no plan below 4 tries')
    for s in range(a0, a1):
        r = np.random.default_rng(100 + s); X = B[r.permutation(len(B))]; w, c, low, rho = [], [], [], []
        for g in test:
            P = closeness(X, g, r, M); G = [h for h in every if h != g]; W = bins(P, g, r); w.append(allot(W, L, g)); low.append(allot(W, L, g, LOW))
            rho.append(np.corrcoef([P[ids[h], :, 1].mean() for h in G], [Y[ids[h], 1].mean() for h in G])[0, 1])
            for h in every: P[ids[h], :, 1] -= P[ids[h], :, 1].mean()
            c.append(allot(bins(P, g, r), L, g))
        sv = lambda res: 1 - np.mean([x[0] for x in res]) / np.interp(np.mean([x[1] for x in res]), NS, T.mean(0)); q = interval(w, L, r); qc = interval(c, L, r)
        print(f'{s} {sv(w):6.3f} [{q[0]:6.3f}, {q[1]:6.3f}] corr {np.mean(rho):5.2f} | centred {sv(c):6.3f} [{qc[0]:6.3f}, {qc[1]:6.3f}] | from 4 up {sv(low):6.3f} | plans with a 1: {sum(1 in x[2] for x in w)} centred {sum(1 in x[2] for x in c)} of 8  {time.time() - t0:.0f} s')
    sys.exit()
real = {}; hp = {}
for g in test: P = closeness(B, g, rng); real[g] = bins(P, g, rng); hp.update(zip(ids[g], ((P[ids[g], :, 0] > 0) == truth[ids[g]][:, None]).mean(1)))
print(f'\nbuild hit, closest tenth {np.mean([hp[i] for i in close]):.3f}, outside tables {np.mean([hp[i] for i in nt]):.3f}, all, fields equal {np.mean([np.mean([hp[i] for i in ids[g]]) for g in test]):.3f}')
rr = [allot(real[g], L, g) for g in test]; report('build', rr, T); print('   95%', interval(rr, L, rng).round(3), 'plans', [x[2] for x in rr])
report("build's plan, bins by lot", [(np.mean([L[g][ids[g], NS.index(n)].mean() for n in x[2]]), np.mean(x[2])) for g, x in zip(test, rr)], T)
within = []
for g, x in zip(test, rr): w = real[g][ids[g]].mean(0); within.append((sum(w[b] * L[g][ids[g], NS.index(n)].mean() for b, n in enumerate(x[2])), x[1]))
report('build, files swapped in own field', within, T)
flat = np.full((len(d), 4), .25); lot = [allot(flat, L, g) for g in test]; report('pure lottery, plan learned', lot, T); print('   plans', [x[2] for x in lot])
report('build, no plan below 4 tries', [allot(real[g], L, g, LOW) for g in test], T); print(f'{time.time() - t0:.0f} s')
