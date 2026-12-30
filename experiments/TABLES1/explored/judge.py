"""usage: judge.py scored.pkl[,more] fit0.pkl,fit1.pkl"""
import sys, pickle, numpy as np; sys.dont_write_bytecode = True
from collections import Counter
from load import load
from ways import WAYS
meta, Q, G = load(sys.argv[1]); G = np.array(G); L = Q['L']; P = {}
for f in sys.argv[2].split(','):
    for k, v in pickle.load(open(f, 'rb')).items(): P[k] = np.where(np.isnan(v), P.get(k, np.full(v.shape, np.nan)), v)
assert all(np.isfinite(v).all() for v in P.values()); fields = sorted(set(G)); n = np.bincount(Q['t'], minlength=len(meta))
pick = {k: v.argmin(1) for k, v in P.items()}; at = lambda i: L[np.arange(len(L)), i]; table = lambda v: np.bincount(Q['t'], v, minlength=len(meta)) / n
S = {k: table(at(v)) for k, v in pick.items()}; fm = lambda v: np.mean([v[G == f].mean() for f in fields]); ix = [np.where(G == f)[0] for f in fields]; r = np.random.default_rng(1); draws = [i[r.integers(len(i), size=(2000, len(i)))] for i in ix]
def ci(d): b = np.mean([d[i].mean(1) for i in draws], 0); return np.quantile(b, [.025, .975])
print(len(meta), 'tables', len(L), 'questions (columns)', dict(Counter(G.tolist()))); print('loss of each way'); [print(f'  {w:24s} {fm(table(L[:, i])):.4f}') for i, w in enumerate(WAYS)]
print('loss of each chooser'); [print(f'  {k:30s} {fm(v):.4f}') for k, v in S.items()]
for a, b in [('build', 'always the winner'), ('look', 'always the winner'), ('build', 'look'), ('trial run', 'always the winner'), ('build', 'trial run'), ('trial run, read by a learner', 'trial run'), ('trial run, read by a learner', 'build'), ('look and build', 'build'), ('build, shuffled (control)', 'always the winner')]:
    d = S[b] - S[a]; lo, hi = ci(d); print(f'  {a} against {b}: saves {100 * fm(d) / fm(S[b]):+.1f}% [{100 * lo / fm(S[b]):+.1f}, {100 * hi / fm(S[b]):+.1f}]; fields where it helps {sum(d[i].mean() > 0 for i in ix)} of {len(fields)}')
a, b = at(pick['look']), at(pick['build']); dis = pick['look'] != pick['build']; far = dis & (P['look'][np.arange(len(L)), pick['build']] > 0)
print(f'look and build disagree in {dis.mean():.3f}; build better {np.mean(b[dis] < a[dis]):.3f}, look better {np.mean(b[dis] > a[dis]):.3f}')
dt = np.bincount(Q['t'], np.where(dis, a - b, 0), minlength=len(meta)) / np.maximum(np.bincount(Q['t'], dis, minlength=len(meta)), 1); print('  mean gain of build there', fm(dt).round(4), ci(dt).round(4))
for f in fields: print(f'  {f:14s}', *(f'{k[:12]} {S[k][G == f].mean():.3f}' for k in ('always the winner', 'look', 'build', 'trial run', 'trial run, read by a learner')))
print('named by build', [(WAYS[i], round(c / len(L), 3)) for i, c in Counter(pick['build'].tolist()).most_common()])
