"""usage: tries.py tables.pkl[,more] part parts out.pkl [rounds] : the same hidings as TABLES1/score_columns.py, but every single try is kept.
Z[question, try, way] = loss of the way on that try in that column; a column with no cell hidden in that try gets the table's mean of that try."""
import sys, pickle, time, os, numpy as np, warnings; warnings.filterwarnings('ignore'); sys.dont_write_bytecode = True
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'TABLES1')); a = sys.argv; sys.argv = ['x', os.devnull, '0', '1', os.devnull]
src = open(os.path.join(sys.path[0], 'score_columns.py')).read(); from ways import *
exec('import re\n' + src[src.index('def colbuild'):src.index('rows = {k')].replace("def colbuild", "CB = [0] * 9\ndef colbuild", 1))
recs = [r for f in a[1].split(',') for r in pickle.load(open(f, 'rb'))]; part, parts, R = int(a[2]), int(a[3]), int(a[5]) if len(a) > 5 else 20
rows = {k: [] for k in ('t', 'j', 'q', 'L', 'Z', 'cells')}; T = 0; t0 = time.time(); spent = 0
for q, r in enumerate(recs):
    if q % parts != part: continue
    X = r['X']; s = X.std(0)
    if (s <= 0).any() or not np.isfinite(X).all(): continue
    rng = np.random.default_rng(int(r['h'][:12], 16)); mine = np.random.default_rng([int(r['h'][:12], 16), 7])
    for m in range(2):
        H = hide(X.shape, rng); W = ~H; l, c = closs(fill(X, W), X, H, s); sv = np.nanstd(np.where(W, X, np.nan), 0); sv = np.where(sv > 0, sv, 1.)
        for _ in range(5): hide(X.shape, rng, seen=W)
        build(X, W, rng); Z = np.zeros((X.shape[1], R, len(WAYS))); u = time.time()
        for k in range(R):
            h = hide(X.shape, mine, seen=W) & W; e, b = closs(fill(X, W & ~h), X, h, sv); mean = (e * b[:, None]).sum(0) / max(b.sum(), 1); Z[:, k] = np.where(b[:, None] > 0, e, mean)
        spent += time.time() - u
        for j in np.where(c > 0)[0]:
            for k, v in zip(rows, (T, j, m, l[j], Z[j].astype(np.float32), W.sum())): rows[k].append(v)
    T += 1
pickle.dump((T, {k: np.array(v) for k, v in rows.items()}), open(a[4], 'wb')); print('tables', T, 'questions', len(rows['t']), 'seconds', round(time.time() - t0, 1), 'one try of every way, ms', round(1000 * spent / T / 2 / R, 2))
