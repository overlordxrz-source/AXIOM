"""Recount of X3 with separate code (scipy-free), plus labelled post hoc descriptions."""
import json, itertools
import numpy as np
R = [json.loads(l) for l in open('results/X3/main/run.jsonl')]
B = {r['seed']: r for r in R if r['kind'] == 'body'}; F = {(r['seed'], r['table']): r for r in R if r['kind'] == 'fit'}
def rk(v): return np.argsort(np.argsort(v)).astype(float)          # no ties expected; asserted
def sp(a, b): assert len(set(a)) == len(a) and len(set(b)) == len(b); return np.corrcoef(rk(a), rk(b))[0, 1]
def p2(a, b, n=100000):
    g, x, y = np.random.default_rng(5), rk(a), rk(b); r = abs(np.corrcoef(x, y)[0, 1])
    return np.mean([abs(np.corrcoef(x, g.permutation(y))[0, 1]) >= r-1e-12 for _ in range(n)])
ok = [s for s in B if B[s]['held'] >= .99]
print('invalid', {s: round(B[s]['held'], 3) for s in B if s not in ok}, 'fits from them', {s: [round(F[s, t]['held'], 3) for t in ('Z48', 'Z4xZ12')] for s in B if s not in ok})
for name, S in (('registered, valid bodies', ok), ('post hoc, all 24', list(B))):
    q, n, a, b = ([B[s]['Q'] for s in S], [B[s]['N'] for s in S], [F[s, 'Z48']['held'] for s in S], [F[s, 'Z4xZ12']['held'] for s in S])
    print(name, len(S), 'Q~Z48 %.3f  Q~Z4xZ12 %.3f  N~mean %.3f  Z48~Z4xZ12 %.3f' % (sp(q, a), sp(q, b), sp(n, np.add(a, b)), sp(a, b)))
    if S is ok: print('  post hoc two-sided permutation p: Q~Z4xZ12 %.4f, N~mean %.4f' % (p2(q, b), p2(n, np.add(a, b))))
    print('  mean held Z48 %.3f sd %.3f; Z4xZ12 %.3f sd %.3f; accepted (val>=.9) %d, %d; min held among accepted %.3f' % (np.mean(a), np.std(a, ddof=1), np.mean(b), np.std(b, ddof=1), *[sum(F[s, t]['val'] >= .9 for s in S) for t in ('Z48', 'Z4xZ12')], min(F[s, t]['held'] for s in S for t in ('Z48', 'Z4xZ12') if F[s, t]['val'] >= .9)))
# how well does a short trial predict the outcome, against the readout? validation at step 250 and 500
for t in ('Z48', 'Z4xZ12'):
    for step in (250, 500):
        v = np.array([dict(map(tuple, F[s, t]['curve'])).get(step, np.nan) for s in ok]); h = np.array([F[s, t]['held'] for s in ok]); k = ~np.isnan(v)
        x, y = [np.array([(u < z).sum()+((u == z).sum()+1)/2 for z in u]) for u in (v[k], h[k])]
        print('post hoc trial', t, step, 'rho(val, final held) %.3f' % np.corrcoef(x, y)[0, 1], int(k.sum()))
