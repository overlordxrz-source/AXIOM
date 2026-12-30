"""usage: verdict.py scored.pkl[,more] main|fields : the registered comparisons. One question = the hidden cells of one column of one table."""
import sys, time, warnings, numpy as np; warnings.filterwarnings('ignore'); sys.dont_write_bytecode = True
from collections import Counter
from sklearn.linear_model import Ridge
from sklearn.preprocessing import QuantileTransformer, StandardScaler
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.decomposition import TruncatedSVD
from load import load, rooms
from ways import WAYS
t0 = time.time(); meta, Q, G = load(sys.argv[1]); mode = sys.argv[2]; G = np.array(G); g = G[Q['t']]; L = Q['L']; Y = L - L.mean(1, keepdims=True); M = len(meta); fields = sorted(set(G)); n = np.bincount(Q['t'], minlength=M); N = np.arange(len(L))
u, inv = np.unique(Q['t'] * 10 + Q['q'], return_inverse=True); rel = lambda A: A - A.mean(1, keepdims=True); TT = np.stack([np.bincount(inv, Q['T'][:, k]) / np.bincount(inv) for k in range(L.shape[1])], 1)[inv]; tc, tt = rel(Q['T']), rel(TT)
B = np.c_[Q['B'], Q['BT']]; tw = [m[1].lower() for m in meta]; cw = [str(meta[t][2][j]).lower() for t, j in zip(Q['t'], Q['j'])]
def weight(ix):
    t = Q['t'][ix]; per = np.bincount(t, minlength=M); c = Counter(G[np.unique(t)].tolist()); w = np.array([1 / per[a] / c[b] for a, b in zip(t, g[ix].tolist())]); return w * len(w) / w.sum()
def bend(A, tr): b = QuantileTransformer(n_quantiles=min(100, len(tr)), random_state=0).fit(A[tr]).transform(A); return b, np.c_[b, np.maximum(b - .5, 0), np.maximum(b - .85, 0)]
def words(tr):
    used = np.unique(Q['t'][tr]); v = TfidfVectorizer(min_df=3, sublinear_tf=True, token_pattern=r'[a-z]{3,}').fit([tw[i] for i in used]); s = TruncatedSVD(20, random_state=0).fit(v.transform([tw[i] for i in used])); a = s.transform(v.transform(tw))[Q['t']]
    v = TfidfVectorizer(min_df=3, sublinear_tf=True, token_pattern=r'[a-z]{2,}').fit([cw[i] for i in tr]); s = TruncatedSVD(10, random_state=0).fit(v.transform([cw[i] for i in tr])); return np.c_[a, s.transform(v.transform(cw))]
def feats(kind, tr):
    if kind == 'look': return np.c_[bend(Q['K'], tr)[1], words(tr)]
    b, h = bend(B, tr)
    if kind == 'build': return h
    if kind == 'judge': return np.c_[tc, tt, h, tc * b[:, [0]], tc * b[:, [8]]]
    if kind == 'look and build': return np.c_[h, bend(Q['K'], tr)[1], words(tr)]
ALPHAS = (300., 3000., 30000.); used_alpha = {}
def learn(kind, tr, te, mix=None):
    """ridge on the loss of every way; how strongly it is held back is settled inside the training tables, the same way for every chooser"""
    T = np.unique(Q['t'][tr]); F = sorted(set(G[T])); r = np.random.default_rng(len(tr))
    out = np.isin(G[T], r.permutation(F)[:max(1, len(F) // 3)]) if len(F) >= 4 else r.random(len(T)) < .33   # whole fields held out when there are several
    o = np.isin(Q['t'][tr], T[out]); target = tr if mix is None else mix; best = []
    A = feats(kind, tr[~o]); s = StandardScaler().fit(A[tr[~o]]); a, b = s.transform(A[tr[~o]]), s.transform(A[tr[o]]); w, v = weight(tr[~o]), weight(tr[o])
    for al in ALPHAS: p = Ridge(alpha=al).fit(a, Y[target[~o]], sample_weight=w).predict(b).argmin(1); best.append((v * L[target[o], p]).sum())
    al = ALPHAS[int(np.argmin(best))]; used_alpha.setdefault(kind + (' mixed' if mix is not None else ''), Counter())[al] += 1
    A = feats(kind, tr); s = StandardScaler().fit(A[tr]); return Ridge(alpha=al).fit(s.transform(A[tr]), Y[target], sample_weight=weight(tr)).predict(s.transform(A[te])).argmin(1)
rng = np.random.default_rng(0); P = {k: np.zeros(len(L), int) for k in ('always the winner', 'look', 'build', 'judge', 'look and build', 'build, mixed up (control)')}
for f in fields:
    te = np.where(g == f)[0]; tr = np.where(g != f)[0]; P['always the winner'][te] = (Y[tr] * weight(tr)[:, None]).sum(0).argmin()
    if mode != 'main': continue
    for k in ('look', 'build', 'judge', 'look and build'): P[k][te] = learn(k, tr, te)
    P['build, mixed up (control)'][te] = learn('build', tr, te, mix=rng.permutation(tr))
P['trial run'] = (Q['T'] + TT).argmin(1); table = lambda v: np.bincount(Q['t'], v, minlength=M) / n; fm = lambda v: np.mean([v[G == f].mean() for f in fields]); ix = [np.where(G == f)[0] for f in fields]; r = np.random.default_rng(1); draws = [i[r.integers(len(i), size=(4000, len(i)))] for i in ix]
S = {k: table(L[N, v]) for k, v in P.items()}; ci = lambda d: np.quantile(np.mean([d[i].mean(1) for i in draws], 0), [.025, .975])
if mode == 'main':
    print(M, 'tables,', len(L), 'questions,', dict(Counter(G.tolist()))); print('LOSS OF EACH WAY (every field the same weight)'); [print(f'  {w:24s} {fm(table(L[:, i])):.4f}') for i, w in enumerate(WAYS)]
    print('LOSS OF EACH CHOOSER, trained on the other fields only'); [print(f'  {k:28s} {fm(v):.4f}', [(WAYS[i], round(c / len(L), 2)) for i, c in Counter(P[k].tolist()).most_common(4)]) for k, v in S.items()]
    R = rooms(sys.argv[1])
    if R:
        win = Counter(P['always the winner'].tolist()).most_common(1)[0][0]; own = np.array([np.mean([np.take_along_axis(a[1 - h], a[h].argmin(1)[:, None], 1).mean() for h in (0, 1)]) for a in R]); one = np.array([a[:, :, win].mean() for a in R]); d = one - own; lo, hi = ci(d); print(f'ROOM: each column its own best way (found on other hidings) saves {100 * fm(d) / fm(one):.1f}% [{100 * lo / fm(one):.1f}, {100 * hi / fm(one):.1f}] against {WAYS[win]}')
        near = np.concatenate([(a.mean(0) <= a.mean(0).min(1, keepdims=True) * 1.05 + 1e-12).sum(1) for a in R]); print('  ways within 5% of the best, share of columns:', {int(k): round(float(np.mean(near == k)), 3) for k in np.unique(near)})
    print('COMPARISONS')
    def cmp(a, b, label=''): d = S[b] - S[a]; lo, hi = ci(d); print(f'  {label}{a} against {b}: saves {100 * fm(d) / fm(S[b]):+.2f}% [{100 * lo / fm(S[b]):+.2f}, {100 * hi / fm(S[b]):+.2f}], fields helped {sum(d[i].mean() > 0 for i in ix)} of {len(fields)}')
    cmp('build', 'always the winner', 'P1 '); cmp('build', 'look', 'P2 ')
    a, b = L[N, P['look']], L[N, P['build']]; dis = P['look'] != P['build']; k = np.bincount(Q['t'], dis, minlength=M); dt = np.where(k > 0, np.bincount(Q['t'], np.where(dis, a - b, 0), minlength=M) / np.maximum(k, 1), 0); lo, hi = ci(dt)
    print(f'  P3 look and build disagree in {dis.mean():.3f} of the questions; there build is better in {np.mean(b[dis] < a[dis]):.3f}, look in {np.mean(b[dis] > a[dis]):.3f}; mean gain of build {fm(dt):.4f} [{lo:.4f}, {hi:.4f}]')
    cmp('judge', 'trial run', 'P5 '); cmp('trial run', 'always the winner'); cmp('build', 'trial run'); cmp('judge', 'build'); cmp('judge', 'always the winner'); cmp('look', 'always the winner'); cmp('look and build', 'build'); cmp('build, mixed up (control)', 'always the winner', 'control: ')
    print('BY FIELD'); [print(f'  {f:14s}', *(f'{k} {S[k][G == f].mean():.3f};' for k in ('always the winner', 'look', 'build', 'trial run', 'judge'))) for f in fields]
else:
    print('P4 SAME FIELD OR OTHER FIELDS, equal number of training tables, five parts, fields with 150 tables or more'); D = {k: [] for k in ('build', 'look')}
    for f in fields:
        T = np.where(G == f)[0]
        if len(T) < 150: continue
        T = rng.permutation(T); res = {(k, s): np.zeros(len(L)) for k in D for s in ('own', 'other')}
        for q in range(5):
            te_t = T[q::5]; own_t = np.setdiff1d(T, te_t); oth_t = np.concatenate([rng.permutation(np.where(G == h)[0])[:int(np.ceil(len(own_t) / (len(fields) - 1)))] for h in fields if h != f]); pool = np.setdiff1d(np.where(G != f)[0], oth_t); oth_t = np.r_[oth_t, rng.permutation(pool)[:max(0, len(own_t) - len(oth_t))]][:len(own_t)]
            te = np.where(np.isin(Q['t'], te_t))[0]
            for k in D:
                for s, tt_ in (('own', own_t), ('other', oth_t)): tr = np.where(np.isin(Q['t'], tt_))[0]; res[k, s][te] = L[te, learn(k, tr, te)]
        row = []
        for k in D: x, y = table(res[k, 'own'])[T], table(res[k, 'other'])[T]; D[k].append((x, y)); row.append(f'{k}: own {x.mean():.4f} other {y.mean():.4f}')
        print(f'  {f:12s} {len(T)}', '; '.join(row), f'; winner {S["always the winner"][T].mean():.4f}')
    for k, v in D.items():
        if v: d = [y - x for x, y in v]; b = np.mean([x[r.integers(len(x), size=(4000, len(x)))].mean(1) for x in d], 0); m = np.mean([y.mean() for _, y in v]); print(f'  P4 {k}: training on the own field saves {100 * np.mean([x.mean() for x in d]) / m:+.2f}% [{100 * np.quantile(b, .025) / m:+.2f}, {100 * np.quantile(b, .975) / m:+.2f}] against other fields')
print('held back by', used_alpha, 'seconds', round(time.time() - t0, 1))
