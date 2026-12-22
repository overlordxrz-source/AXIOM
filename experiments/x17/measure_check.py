"""Why does the registered total bill miss links that are really there? Uses the two CONTROL runs only. Forecast: with the bill limited to 1e4 the positive control's total ratio rises above 1.7 (.6); the bill for reaching the easiest 80% of structures separates the controls at 2 (.6)."""
import pickle, numpy as np, sys
from collections import defaultdict
out = []; say = lambda s: (out.append(s), print(s)); sys.path.insert(0, 'experiments/x17')
import gate_a as g
def load(kind): d = pickle.load(open(f'results/X17/gateA/run_{kind}_50.pkl', 'rb'))['unfamiliar']; L = {n: repr(g.core(t)) for n, t, *_ in g.the_list(kind)}; return d, L
def mean_by(d, L, a, f): m = defaultdict(list); [m[L[n]].append(f(o[a][0])) for n, o in d]; return np.array([np.mean(m[c]) for c in sorted(m)])
r = np.random.default_rng(0)
for kind in ('pos', 'neg'):
    d, L = load(kind)
    for a, b in (('contents', 'links'), ('re-dealt links', 'links')):
        row = []
        for cap in (1e3, 1e4, 1e5, 1e6, 1e7, 1e9): x, y = (mean_by(d, L, q, lambda v: min(v, cap)) for q in (a, b)); row.append(f'{cap:.0e}: {x.mean() / y.mean():.2f}')
        x, y = (np.exp(mean_by(d, L, q, np.log)) for q in (a, b)); I = r.integers(0, len(x), (3000, len(x))); qs = []
        for s in (.5, .7, .8, .9): e = lambda v: np.sort(v)[:int(round(s * len(v)))].sum(); bt = np.array([e(x[i]) / e(y[i]) for i in I[:1000]]); qs.append(f'{s:.0%}: {e(x) / e(y):.2f} [{np.quantile(bt, .025):.2f}, {np.quantile(bt, .975):.2f}]')
        t = (np.log(x) - np.log(y)); say(f'{kind}, {a} / {b}: total by cap ' + ', '.join(row) + ' | bill until a share of the structures is found ' + ', '.join(qs) + f' | typical {np.exp(t.mean()):.2f} [{np.exp(np.quantile(t[I].mean(1), .025)):.2f}, {np.exp(np.quantile(t[I].mean(1), .975)):.2f}]')
    h = mean_by(d, L, 'links', lambda v: min(v, 1e6)); say(f'{kind}: share of the links bill that comes from the dearest 10% of structures: {np.sort(h)[-max(1, len(h) // 10):].sum() / h.sum():.0%}')
open('results/X17/gateA/measure_check.txt', 'w').write('\n'.join(out) + '\n')
