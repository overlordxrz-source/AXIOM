"""usage: lasting.py scored.pkl[,more] tries.pkl[,more] real|rehearsal [alphas r,t,b] : does the help of the relations fade as tries are added?
real: the loss on the truly hidden cells counts. rehearsal: the mean loss of tries 11 to 20 counts, so the tries in hand (1 to 10) are samples of the very thing asked.
Everything else is the same: tables, relations, tries in hand, learner. HELP(n) = loss with n tries minus loss with n tries and the relations."""
import sys, os, pickle, time, warnings, numpy as np; warnings.filterwarnings('ignore'); sys.dont_write_bytecode = True
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'TABLES1'))
from collections import Counter
from sklearn.linear_model import Ridge
from sklearn.preprocessing import QuantileTransformer, StandardScaler
from load import load
t0 = time.time(); meta, Q, _ = load(sys.argv[1]); world = sys.argv[3]; part = 0; ZZ = []; LL = []; cells = []
for f in sys.argv[2].split(','): T, q = pickle.load(open(f, 'rb')); ZZ.append(q['Z']); LL.append(q['L']); cells.append(q['cells'])
Z = np.concatenate(ZZ).astype(float); assert np.array_equal(np.concatenate(LL), Q['L']), 'the two files do not belong together'; cells = np.concatenate(cells)
M = len(meta); size = np.bincount(Q['t'], cells, minlength=M) / np.bincount(Q['t'], minlength=M); keep = np.ones(M, bool)
if part: e = np.quantile(size, [0, .25, .5, .75, 1]); keep = (size >= e[part - 1]) & ((size < e[part]) | (part == 4)); print('quarter', part, 'visible cells', int(size[keep].min()), 'to', int(size[keep].max()))
k = keep[Q['t']]; new = np.cumsum(keep) - 1; Q = {a: b[k] for a, b in Q.items()}; Z = Z[k]; Q['t'] = new[Q['t']]; meta = [m for m, a in zip(meta, keep) if a]; M = len(meta)
c = Counter(m[0] for m in meta); G = np.array(['small fields' if c[m[0]] < 20 else m[0] for m in meta]); g = G[Q['t']]; fields = sorted(set(G)); cf = Counter(G.tolist()); per = np.bincount(Q['t'], minlength=M); w = np.array([1 / per[t] / cf[f] for t, f in zip(Q['t'], g)]); w *= len(w) / w.sum()
L = Q['L']; Y = L - L.mean(1, keepdims=True); N = np.arange(len(L)); u, inv = np.unique(Q['t'] * 10 + Q['q'], return_inverse=True); K = L.shape[1]
rel = lambda A: A - A.mean(-1, keepdims=True); mean = np.stack([[np.bincount(inv, Z[:, r, i]) / np.bincount(inv) for i in range(K)] for r in range(Z.shape[1])]).transpose(2, 0, 1)[inv]; z = np.concatenate([rel(Z), rel(mean)], 2); B = np.c_[Q['B'], Q['BT']]
AL = dict(zip(('relations', 'tries', 'both'), map(float, (sys.argv[4] if len(sys.argv) > 4 else '3000,300,1000').split(',')))); GRID = (1, 2, 3, 5, 10)
if world == 'rehearsal': L = Z[:, 10:].mean(1); Y = L - L.mean(1, keepdims=True)
def guess(feats, al):
    P = np.zeros_like(Y)
    for f in fields: te, tr = g == f, g != f; A = feats(tr); s = StandardScaler().fit(A[tr]); P[te] = Ridge(alpha=al).fit(s.transform(A[tr]), Y[tr], sample_weight=w[tr]).predict(s.transform(A[te]))
    return P
def bend(tr): b = QuantileTransformer(n_quantiles=min(100, int(tr.sum())), random_state=0).fit(B[tr]).transform(B); return np.c_[b, np.maximum(b - .5, 0), np.maximum(b - .85, 0)]
shuffled = np.random.default_rng(3).permutation(len(L)); H = {f: bend(g != f) for f in fields}; P = {'winner': np.stack([np.average(Y[g != f], 0, weights=w[g != f]) for f in fields])[np.searchsorted(fields, g)], 'relations': guess(lambda tr: H[(set(fields) - set(g[tr])).pop()], AL['relations'])}
for n in GRID:
    zn = z[:, :n].mean(1); P['tries', n] = guess(lambda tr: zn, AL['tries']); P['both', n] = guess(lambda tr: np.c_[H[(set(fields) - set(g[tr])).pop()], zn], AL['both'])
P['mixed', 1] = guess(lambda tr: np.c_[H[(set(fields) - set(g[tr])).pop()][shuffled], z[:, 0]], AL['both'])
table = {a: np.bincount(Q['t'], L[N, p.argmin(1)], minlength=M) / per for a, p in P.items()}; ix = [np.where(G == f)[0] for f in fields]; r = np.random.default_rng(1); draw = [i[r.integers(len(i), size=(2000, len(i)))] for i in ix]
S = {a: np.r_[np.mean([v[i].mean() for i in ix]), np.mean([v[d].mean(1) for d in draw], 0)] for a, v in table.items()}; ci = lambda x: '%.4f [%.4f, %.4f]' % (x[0], *np.quantile(x[1:], [.025, .975]))
print(world, M, 'tables', len(L), 'questions', len(fields), 'fields, alphas', AL); print('LOSS winner %.4f relations %.4f' % (S['winner'][0], S['relations'][0]), ' '.join(f'tries{n} {S["tries", n][0]:.4f} both{n} {S["both", n][0]:.4f}' for n in GRID))
D = {n: S['tries', n] - S['both', n] for n in GRID}; [print(f'  HELP({n}) =', ci(D[n])) for n in GRID]; print('  control, relations of other questions: HELP(1) =', ci(S['tries', 1] - S['mixed', 1]))
print('  LEFT = HELP(10) / HELP(1) =', ci(D[10] / D[1]), ' HELP(5) / HELP(1) =', ci(D[5] / D[1])); print('seconds', round(time.time() - t0, 1))
np.save(f'{sys.argv[2].split(",")[0]}.{world}.npy', np.stack([D[n] for n in GRID]))
