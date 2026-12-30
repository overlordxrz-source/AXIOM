"""time for one table and hiding: measuring the build against trying all ways five times. usage: price.py tables.pkl"""
import sys, pickle, time, numpy as np, warnings; warnings.filterwarnings('ignore'); sys.dont_write_bytecode = True
from ways import *; recs = pickle.load(open(sys.argv[1], 'rb'))[:150]; me = __file__.replace('price.py', 'score_columns.py'); src = open(me).read(); ns = {}; sys.argv = ['x', '', '0', '1', '']
exec(src[:src.index('rows = {k: []')].replace("recs = [r for f in sys.argv[1].split(',') for r in pickle.load(open(f, 'rb'))]; ", ''), ns); a = []; b = []; c = []; rng = np.random.default_rng(0)
for r in recs:
    X = r['X']; H = hide(X.shape, rng); W = ~H; t = time.perf_counter(); build(X, W, rng); ns['colbuild'](X, W); a.append(time.perf_counter() - t); t = time.perf_counter()
    for _ in range(5): h = hide(X.shape, rng, seen=W) & W; fill(X, W & ~h)
    b.append(time.perf_counter() - t); t = time.perf_counter(); fill(X, W); c.append(time.perf_counter() - t)
print('median ms for a table: measure the build', round(1000 * np.median(a), 2), '| trial run', round(1000 * np.median(b), 2), '| all eleven ways once', round(1000 * np.median(c), 2))
