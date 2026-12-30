"""usage: score_columns.py tables.pkl[,more] part parts out.pkl [masks] [many]
One question = the hidden cells of one column. Stores the loss of every way, the build and look of that column, and a trial run on that column's visible cells.
many > 0: also re-hides each table that many times, to measure which way really is best for a column (used for the room only)."""
import sys, pickle, time, re, numpy as np, warnings
warnings.filterwarnings('ignore'); sys.dont_write_bytecode = True
from ways import *
recs = [r for f in sys.argv[1].split(',') for r in pickle.load(open(f, 'rb'))]; part, parts = int(sys.argv[2]), int(sys.argv[3]); masks = int(sys.argv[5]) if len(sys.argv) > 5 else 2; many = int(sys.argv[6]) if len(sys.argv) > 6 else 0
CB = ['follows another column', 'follows another in logs', 'second column followed', 'rows: step', 'rows: bend', 'between its side columns', 'like its nearest row', 'pull to ends', 'cells seen']
def colbuild(X, W):
    n, p = X.shape; Xv = np.where(W, X, np.nan); m = np.nanmean(Xv, 0); s = np.nanstd(Xv, 0); s = np.where(s > 0, s, 1.); Z = (Xv - m) / s; Zv = np.where(W, Z, 0)
    w = W.astype(float); N = w.T @ w; C = lambda A: np.nan_to_num(np.where(N >= 4, (A.T @ A) / np.sqrt(np.maximum((A ** 2).T @ w * ((A ** 2).T @ w).T, 1e-12)), 0)); r = np.abs(C(Zv)); np.fill_diagonal(r, 0); rs = np.sort(r, 0)
    if np.nanmin(Xv) > 0: A = np.where(W, np.log(np.where(W, X, 1)), 0); A = np.where(W, A - A.sum(0) / w.sum(0), 0); q = np.abs(C(A)); np.fill_diagonal(q, 0); rl = q.max(0)
    else: rl = rs[-1]
    out = np.zeros((p, len(CB))); _, dist = near(Zv, W)
    for j in range(p):
        z = Z[:, j]; v = z[W[:, j]]; far = np.median(np.abs(v[:, None] - v[None])[np.triu_indices(len(v), 1)]) + 1e-9
        side = [c for c in (j - 1, j + 1) if 0 <= c < p]; e = np.nanmean(np.stack([Xv[:, c] for c in side]), 0) - X[:, j]; e = e[W[:, j] & np.isfinite(e)] / s[j]
        g = np.where(W[:, j])[0]; E = dist[np.ix_(g, g)]; nn = np.abs(z[g] - z[g][np.argmin(E, 1)])
        out[j] = [rs[-1, j], rl[j], rs[-2, j], min(4, np.median(np.abs(np.diff(v))) / far), min(6, np.median(np.abs(np.diff(v, 2))) / far), min(6, np.median(np.abs(e)) / far) if len(e) else 6, min(4, np.median(nn) / far), np.abs(v).max(), W[:, j].sum()]
    return np.nan_to_num(out)
def collook(r):
    X = r['X']; t = look(r); o = []
    for j in range(X.shape[1]):
        c = [row[j] for row in r['raw']]; d = np.array([len(a.split('.')[1].rstrip('% $*}')) if '.' in a else 0 for a in c]); h = r['head'][j]
        o.append([*t, j, X.shape[1] - 1 - j, d.mean(), d.std(), np.log10(np.median(np.abs(X[:, j])) + 1e-6), X[:, j].min() > 0, bool(re.search(r'\d', h)), len(h), np.mean(X[:, j] == np.round(X[:, j]))])
    return np.array(o, float)
def closs(F, X, H, s):
    e = np.where(H, np.minimum(np.abs(F - X) / s, 3), 0).sum(1); c = H.sum(0); return (e / np.maximum(c, 1)).T, c   # columns x ways
rows = {k: [] for k in ('t', 'j', 'q', 'L', 'B', 'BT', 'K', 'T', 'c')}; meta = []; room = []; t0 = time.time()
for q, r in enumerate(recs):
    if q % parts != part: continue
    X = r['X']; s = X.std(0)
    if (s <= 0).any() or not np.isfinite(X).all(): continue
    rng = np.random.default_rng(int(r['h'][:12], 16)); K = collook(r); t = len(meta); meta.append((r['group'], r['words'], r['head'], r['doc'], r['sid']))
    for m in range(masks):
        H = hide(X.shape, rng); W = ~H; l, c = closs(fill(X, W), X, H, s); sv = np.nanstd(np.where(W, X, np.nan), 0); sv = np.where(sv > 0, sv, 1.); A = np.zeros(l.shape); C = np.zeros(X.shape[1])
        for _ in range(5):
            h = hide(X.shape, rng, seen=W) & W; a, b = closs(fill(X, W & ~h), X, h, sv); A += a * b[:, None]; C += b
        A = (A + .5 * A.sum(0) / max(C.sum(), 1)) / (C + .5)[:, None]   # a column rarely tried leans on its table
        cb = colbuild(X, W); bt = build(X, W, rng)
        for j in np.where(c > 0)[0]:
            for k, v in zip(rows, (t, j, m, l[j], cb[j], bt, K[j], A[j], c[j])): rows[k].append(v)
    if many:
        acc = np.zeros((2, X.shape[1], len(WAYS))); cc = np.zeros((2, X.shape[1]))
        for u in range(many):
            H = hide(X.shape, rng); l, c = closs(fill(X, ~H), X, H, s); acc[u % 2] += l * c[:, None]; cc[u % 2] += c
        room.append(acc / np.maximum(cc, 1)[..., None])
pickle.dump((meta, {k: np.array(v) for k, v in rows.items()}, room), open(sys.argv[4], 'wb')); print('tables', len(meta), 'questions', len(rows['t']), 'seconds', round(time.time() - t0, 1))
