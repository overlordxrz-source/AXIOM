"""usage: measure.py scored.pkl[,more] tries.pkl[,more] [quarter 1-4] : how many tries of every way are the relations worth, foretold and measured.
FORETOLD: only from tries 1 and 2 (their agreement gives what lasts, their difference the noise) and the relation guesses, by the normal formula of WORTH_IN_TRIES.md.
MEASURED: the real loss of three learned choosers (relations; n tries; both), each trained on the other fields only."""
import sys, os, pickle, time, warnings, numpy as np; warnings.filterwarnings('ignore'); sys.dont_write_bytecode = True
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'TABLES1'))
from collections import Counter
from sklearn.linear_model import Ridge
from sklearn.preprocessing import QuantileTransformer, StandardScaler
from load import load
t0 = time.time(); meta, Q, _ = load(sys.argv[1]); part = int(sys.argv[3]) if len(sys.argv) > 3 else 0; ZZ = []; LL = []; cells = []
for f in sys.argv[2].split(','): T, q = pickle.load(open(f, 'rb')); ZZ.append(q['Z']); LL.append(q['L']); cells.append(q['cells'])
Z = np.concatenate(ZZ).astype(float); assert np.array_equal(np.concatenate(LL), Q['L']), 'the two files do not belong together'; cells = np.concatenate(cells)
M = len(meta); size = np.bincount(Q['t'], cells, minlength=M) / np.bincount(Q['t'], minlength=M); keep = np.ones(M, bool)
if part: e = np.quantile(size, [0, .25, .5, .75, 1]); keep = (size >= e[part - 1]) & ((size < e[part]) | (part == 4)); print('quarter', part, 'visible cells', int(size[keep].min()), 'to', int(size[keep].max()))
k = keep[Q['t']]; new = np.cumsum(keep) - 1; Q = {a: b[k] for a, b in Q.items()}; Z = Z[k]; Q['t'] = new[Q['t']]; meta = [m for m, a in zip(meta, keep) if a]; M = len(meta)
c = Counter(m[0] for m in meta); G = np.array(['small fields' if c[m[0]] < 20 else m[0] for m in meta]); g = G[Q['t']]; fields = sorted(set(G)); cf = Counter(G.tolist()); per = np.bincount(Q['t'], minlength=M); w = np.array([1 / per[t] / cf[f] for t, f in zip(Q['t'], g)]); w *= len(w) / w.sum()
L = Q['L']; Y = L - L.mean(1, keepdims=True); N = np.arange(len(L)); u, inv = np.unique(Q['t'] * 10 + Q['q'], return_inverse=True); K = L.shape[1]
rel = lambda A: A - A.mean(-1, keepdims=True); mean = np.stack([[np.bincount(inv, Z[:, r, i]) / np.bincount(inv) for i in range(K)] for r in range(Z.shape[1])]).transpose(2, 0, 1)[inv]; z = np.concatenate([rel(Z), rel(mean)], 2); B = np.c_[Q['B'], Q['BT']]
AL = dict(relations=3000., tries=300., both=3000.); GRID = (1, 2, 3, 5, 8, 12, 20); START = (1, 2, 3, 5)
def guess(feats, al):
    P = np.zeros_like(Y)
    for f in fields: te, tr = g == f, g != f; A = feats(tr); s = StandardScaler().fit(A[tr]); P[te] = Ridge(alpha=al).fit(s.transform(A[tr]), Y[tr], sample_weight=w[tr]).predict(s.transform(A[te]))
    return P
def bend(tr): b = QuantileTransformer(n_quantiles=min(100, int(tr.sum())), random_state=0).fit(B[tr]).transform(B); return np.c_[b, np.maximum(b - .5, 0), np.maximum(b - .85, 0)]
P = {'winner': np.stack([np.average(Y[g != f], 0, weights=w[g != f]) for f in fields])[np.searchsorted(fields, g)], 'relations': guess(bend, AL['relations'])}
for n in GRID: P['tries', n] = guess(lambda tr: z[:, :n].mean(1), AL['tries'])
for n in START: P['both', n] = guess(lambda tr: np.c_[bend(tr), z[:, :n].mean(1)], AL['both'])
table = {a: np.bincount(Q['t'], L[N, p.argmin(1)], minlength=M) / per for a, p in P.items()}; ix = [np.where(G == f)[0] for f in fields]; r = np.random.default_rng(1); draw = [i[r.integers(len(i), size=(2000, len(i)))] for i in ix]
S = {a: np.r_[np.mean([v[i].mean() for i in ix]), np.mean([v[d].mean(1) for d in draw], 0)] for a, v in table.items()}   # first the value, then 2,000 redraws of the tables
def cross(target, curve):   # smallest n at which the tries are as good; between grid points straight in log n; 0.5 = less than one, 40 = more than twenty
    lg = np.log(GRID); hit = curve <= target
    if hit[0]: return .5
    if not hit.any(): return 40.
    i = hit.argmax(); a, b = curve[i - 1], curve[i]; return float(np.exp(lg[i - 1] + (lg[i] - lg[i - 1]) * (a - target) / (a - b)))
curve = np.stack([S['tries', n] for n in GRID]); star = np.array([cross(S['relations'][d], curve[:, d]) for d in range(curve.shape[1])]); show = lambda x: 'under 1' if x < 1 else 'over 20' if x > 20 else f'{x:.1f}'
print(M, 'tables', len(L), 'questions', dict(cf)); print('LOSS  winner %.4f  relations %.4f ' % (S['winner'][0], S['relations'][0]), ' '.join(f'tries{n} {S["tries", n][0]:.4f}' for n in GRID), ' '.join(f'both{n} {S["both", n][0]:.4f}' for n in START))
# foretold
cov = lambda A, B: ((A - np.average(A, 0, weights=w)) * w[:, None]).T @ (B - np.average(B, 0, weights=w)) / w.sum(); R = P['relations']; a, b = z[:, 0], z[:, 1]; last = (cov(a, b) + cov(b, a)) / 2; noise = (cov(a, a) + cov(b, b)) / 2 - last; Cz = (cov(a, Y) + cov(b, Y)) / 2; Cr = cov(R, Y); Rz = (cov(R, a) + cov(R, b)) / 2; RR = cov(R, R); mu = np.average(Y, 0, weights=w); e = np.random.default_rng(2).normal(size=(60000, K)); e = np.r_[e, -e]
def expl(A, C): v, U = np.linalg.eigh((A + A.T) / 2); o = v > v.max() * 1e-3; H = (U[:, o].T @ C) / np.sqrt(v[o])[:, None]; return H.T @ H
def low(V): v, U = np.linalg.eigh(V); return (mu + e @ (U * np.sqrt(np.maximum(v, 0))).T).min(1).mean()
def VT(n): return low(expl(last + noise / n, Cz))
def VB(n): return low(expl(np.block([[RR, Rz], [Rz.T, last + noise / n]]), np.r_[Cr, Cz]))
fine = np.exp(np.linspace(np.log(.25), np.log(400), 60)); fc = np.array([VT(n) for n in fine]); inv_ = lambda x: float(np.exp(np.interp(-x, -fc, np.log(fine)))) if x > fc.min() else np.inf
f0 = inv_(low(expl(RR, Cr))); lo, hi = np.quantile(star, [.025, .975]); base = L.mean(1); m0 = np.mean([table_mean for table_mean in [np.average(base, weights=w)]])
print(f'WORTH OF THE RELATIONS IN TRIES  foretold {f0:.1f}   measured {show(star[0])} [{show(lo)}, {show(hi)}]')
print('FORETOLD LOSS relations %.4f ' % (m0 + low(expl(RR, Cr))), ' '.join(f'tries{n} {m0 + VT(n):.4f}' for n in GRID), 'endless tries %.4f ' % (m0 + VT(1e9)), ' '.join(f'both{n} {m0 + VB(n):.4f}' for n in START))
for n in START:
    s = np.array([cross(S['both', n][d], curve[:, d]) for d in range(curve.shape[1])]); lo, hi = np.quantile(s, [.025, .975]); f = inv_(VB(n)); print(f'  with {n} tries in hand the relations save: foretold {f - n:.1f} more tries, measured: {n} + relations = {show(s[0])} [{show(lo)}, {show(hi)}] tries alone')
d = S['relations'] - S['tries', 1]; print('relations against one try: saves %.2f%% [%.2f, %.2f]' % (-100 * d[0] / S['tries', 1][0], *np.quantile(-100 * d / S['tries', 1][0], [.025, .975])))
print('seconds', round(time.time() - t0, 1))
