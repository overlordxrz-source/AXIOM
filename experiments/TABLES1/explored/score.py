"""usage: score.py tables.pkl[,more.pkl] part parts out.pkl [masks] : loss of every way on hidden cells, build of the visible cells, trial run inside the visible cells"""
import sys, pickle, time, numpy as np, warnings
warnings.filterwarnings('ignore'); sys.dont_write_bytecode = True
from ways import *
recs = [r for f in sys.argv[1].split(',') for r in pickle.load(open(f, 'rb'))]; part, parts = int(sys.argv[2]), int(sys.argv[3]); masks = int(sys.argv[5]) if len(sys.argv) > 5 else 3
out = []; t0 = time.time(); bad = 0; tt = np.zeros(3)
for q, r in enumerate(recs):
    if q % parts != part: continue
    X = r['X']; s = X.std(0); 
    if (s <= 0).any() or not np.isfinite(X).all(): bad += 1; continue
    rng = np.random.default_rng(int(r['h'][:12], 16)); L = []; B = []; T = []
    for _ in range(masks):
        H = hide(X.shape, rng); W = ~H; t = time.perf_counter(); F = fill(X, W); tt[0] += time.perf_counter() - t; L.append(loss(F, X, H, s))
        t = time.perf_counter(); B.append(build(X, W, rng)); tt[1] += time.perf_counter() - t; t = time.perf_counter(); inner = []; sv = np.where(W, X, np.nan); sv = np.nanstd(sv, 0); sv = np.where(sv > 0, sv, 1.)
        for _ in range(3):
            h = hide(X.shape, rng, seen=W) & W
            if h.any(): inner.append(loss(fill(X, W & ~h), X, h, sv))
        T.append(np.mean(inner, 0) if inner else np.zeros(len(WAYS))); tt[2] += time.perf_counter() - t
    out.append(dict(sid=r['sid'], doc=r['doc'], group=r['group'], field=r['field'], words=r['words'], look=look(r), L=np.array(L), B=np.array(B), T=np.array(T)))
pickle.dump(out, open(sys.argv[4], 'wb')); print('scored', len(out), 'left out', bad, 'seconds', round(time.time() - t0, 1), 'per table and mask, ms: all ways once', *(1000 * tt / max(1, len(out) * masks)).round(2), '(ways, build, trial run)')
