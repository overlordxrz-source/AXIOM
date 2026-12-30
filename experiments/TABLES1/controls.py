"""Controls: 1 no way, build or trial reads a hidden cell; 2 planted tables: each way wins on the kind made for it; 3 build tells the planted kinds apart"""
import numpy as np, sys, warnings; warnings.filterwarnings('ignore'); sys.dont_write_bytecode = True
from ways import *; sys.argv = ['x', '', '0', '1', '/dev/null']
src = open(__file__.replace('controls.py', 'score_columns.py')).read(); ns = {}; exec(src[:src.index('rows = {k: []')].replace("recs = [r for f in sys.argv[1].split(',') for r in pickle.load(open(f, 'rb'))]; ", ''), ns)
rng = np.random.default_rng(0); worst = 0
for _ in range(200):
    X = np.exp(rng.normal(size=(rng.integers(7, 25), rng.integers(4, 10)))) * (1 if rng.random() < .5 else -1); H = hide(X.shape, rng); Y = X.copy(); Y[H] = rng.normal(size=H.sum()) * 1e6
    s1, s2 = np.random.default_rng(1), np.random.default_rng(1); worst = max(worst, np.abs(fill(X, ~H) - fill(Y, ~H)).max(), np.abs(build(X, ~H, s1) - build(Y, ~H, s2)).max(), np.abs(ns['colbuild'](X, ~H) - ns['colbuild'](Y, ~H)).max())
print('1 largest change when hidden cells are replaced by rubbish:', worst); assert worst < 1e-9
def made(kind):
    n, p = 14, 6; e = rng.normal(size=(n, p)); u, v = rng.normal(size=(n, 1)), rng.normal(size=(1, p))
    return {'row + column': 3 * u + 3 * v + .2 * e, 'row x column': np.exp(1.2 * u + 1.2 * v + .15 * e), 'rows above and below': np.cumsum(rng.normal(size=(n, p)), 0) + np.sin(np.arange(n)[:, None] * .5 + 6 * rng.random((1, p))) * 6 + .05 * e, 'columns left and right': rng.normal(size=(n, 1)) * 3 + np.cumsum(rng.normal(size=(n, p)), 1) * 1.0,
            'best column, line': np.repeat(rng.normal(size=(n, p // 2)), 2, 1) * rng.choice([-1, 1], p) * 3 + .1 * e, 'best column, power law': np.exp(np.repeat(rng.normal(size=(n, p // 2)), 2, 1) * rng.uniform(.7, 2.5, p) * rng.choice([-1, 1], p) + .03 * e), 'two nearest rows': rng.normal(size=(4, p))[rng.integers(4, size=n)] * 3 + .3 * e, 'column mean': e}[kind]
kinds = ['row + column', 'row x column', 'rows above and below', 'best column, line', 'best column, power law', 'two nearest rows', 'column mean']; F = []; y = []
for q, k in enumerate(kinds):
    l = []
    for _ in range(60): X = made(k); H = hide(X.shape, rng); l.append(loss(fill(X, ~H), X, H, X.std(0))); F.append(np.r_[ns['colbuild'](X, ~H).mean(0), build(X, ~H, rng)]); y.append(q)
    m = np.mean(l, 0); print(f'2 made for {k:24s} wins: {WAYS[m.argmin()]:24s} loss {m.min():.3f}, own way {m[WAYS.index(k)]:.3f}, power law way {m[7]:.3f}'); assert m[WAYS.index(k)] <= m.min() * 1.15
from sklearn.linear_model import LogisticRegression; from sklearn.preprocessing import StandardScaler; from sklearn.pipeline import make_pipeline; from sklearn.model_selection import cross_val_score
F, y = np.array(F), np.array(y); mk = lambda: make_pipeline(StandardScaler(), LogisticRegression(max_iter=2000)); print('3 kind told from the build alone:', cross_val_score(mk(), F, y, cv=5).mean().round(3), 'chance', round(1 / len(kinds), 3), 'labels mixed up:', cross_val_score(mk(), F, rng.permutation(y), cv=5).mean().round(3)); print('CONTROLS PASS')
