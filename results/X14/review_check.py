"""My own check of the review's main findings (2026-12-20, after scoring; exploratory). python results/X14/review_check.py"""
import sys, json, numpy as np; sys.path.insert(0, 'experiments/x14'); from x14 import *
from scipy import stats
ci = lambda v: (lambda m, h: f'{m:+.2f} [{m-h:+.2f}, {m+h:+.2f}]')(np.mean(v), stats.t.ppf(.975, len(v) - 1) * np.std(v, ddof=1) / len(v) ** .5)
print('F1. agreement of each unpractised test rule with the closest of the 256 practised rules, practised population, 20,000 fresh comparisons'); al = []
for s in range(6):
    r = np.random.default_rng([s, 77]); a, b = WORLD['asym'](r, 20000), WORLD['asym'](r, 20000); ask = [int(i) for i in askedrules(s)[:10]]; tr = [int(i) for i in E.rules(s, E.blind().RULES)[0]]; S = lambda i: np.where(E.kmany(i, a) < E.kmany(i, b), 1., -1.).reshape(20000, -1).astype(np.float32); ag = 50 + 50 * np.abs(S(ask).T @ S(tr) / 20000).max(1); al += list(ag); assert not set(ask) & set(tr)
al = np.array(al); print(f'  median {np.median(al):.1f}, range {al.min():.1f} to {al.max():.1f}; >=90%: {(al >= 90).sum()}/60; >=95%: {(al >= 95).sum()}/60')
R = {(w, s): json.load(open(f'results/X14/A_{w}_{s}.json'))['rec'] for w in ('asym', 'new') for s in range(6)}; K = sorted({q[c] for q in R['asym', 0] for c in 'ab'}); ix = {k: i for i, k in enumerate(K)}
def both(f, nb=10000):
    T = np.zeros((6, 12, 12)); N = T.copy(); g = np.random.default_rng(5)
    for s in range(6):
        for q in R['asym', s]: T[s, ix[q['a']], ix[q['b']]] += f(q['r']); N[s, ix[q['a']], ix[q['b']]] += 1
    o = []
    for _ in range(nb): w = np.bincount(g.integers(12, size=12), minlength=12); W2 = np.outer(w, w); sd = g.integers(6, size=6); o.append(np.mean([(T[i] * W2).sum() / (N[i] * W2).sum() for i in sd]))
    return np.percentile(o, [2.5, 97.5]).round(2)
m = lambda w, n, q: np.array([np.mean([e['r'][n][q] for e in R[w, s]]) for s in range(6)])
print('F2. true - gw'); [print(f'  {q}: seeds {ci(m("asym", "true", q) - m("asym", "gw", q))}; seeds and families {both(lambda r: r["true"][q] - r["gw"][q])}') for q in ('match', 'acc')]
print('F3. matching, aligned reading: true_c', m('asym', 'true_c', 'match').mean().round(1), 'none_c', m('asym', 'none_c', 'match').mean().round(1))
print('F4. changed minus practised population, matching / rules'); [print(f'  {n:8s} {(m("new", n, "match") - m("asym", n, "match")).mean():+.1f} / {(m("new", n, "acc") - m("asym", n, "acc")).mean():+.1f}') for n in ('true', 'met', 'ref', 'gw', 'isomap', 'pca', 'none', 'none_c', 'oracle')]
