"""Eleven ways to fill hidden cells of a number table, the relations its visible cells obey (build), and its outward look."""
import numpy as np, re
WAYS = ['column mean', 'row score', 'row + column', 'row x column', 'one factor', 'two factors', 'best column, line', 'best column, power law', 'two nearest rows', 'rows above and below', 'columns left and right']
def fac(Z, W, k, lam, it=12):
    """ridge factor model on standardised visible cells"""
    n, p = Z.shape; Z0 = np.where(W, Z, 0); w = W.astype(float); u, s, vt = np.linalg.svd(Z0, full_matrices=False); V = vt[:k].T * np.sqrt(s[:k]) / max(n, 1) ** .25; I = lam * np.eye(k)
    for _ in range(it):
        U = np.linalg.solve(np.einsum('ij,ja,jb->iab', w, V, V) + I, (Z0 @ V)[..., None])[..., 0]
        V = np.linalg.solve(np.einsum('ij,ia,ib->jab', w, U, U) + I, (Z0.T @ U)[..., None])[..., 0]
    return U @ V.T
def two(X, W):
    """row + column fit, row effects shrunk"""
    r = np.zeros(len(X)); X0 = np.where(W, X, 0); nr = W.sum(1); nc = W.sum(0)
    for _ in range(8):
        c = ((X0 - r[:, None]) * W).sum(0) / nc; r = ((X0 - c) * W).sum(1) / (nr + .5)
    return r[:, None] + c
def lines(Z, W):
    """each column from the one other column it follows best; slope shrunk"""
    n, p = Z.shape; Z0 = np.where(W, Z, 0); w = W.astype(float); N = w.T @ w; sx = Z0.T @ w; sxx = (Z0 ** 2).T @ w; sxy = Z0.T @ Z0   # sx[a,b]: sum of column a where b is seen
    with np.errstate(all='ignore'):
        mx = sx / N; cov = sxy / N - mx * mx.T; vx = sxx / N - mx ** 2; r = cov / np.sqrt(vx * vx.T)
    r = np.where((N >= 4) & np.isfinite(r), r, 0); np.fill_diagonal(r, 0); out = np.zeros((n, p)); score = np.abs(r) * (N >= 4)
    order = np.argsort(-score, 0)
    for j in range(p):
        done = np.zeros(n, bool)
        for a in order[:3, j]:
            if score[a, j] <= 0: break
            b = r[a, j] * np.sqrt(vx[j, a] / vx[a, j]) * N[a, j] / (N[a, j] + 1); g = W[:, a] & ~done; out[g, j] = mx[j, a] + b * (Z[g, a] - mx[a, j]); done |= g
    return out, score.max(0)
def near(Z, W, k=2):
    w = W.astype(float); Z0 = np.where(W, Z, 0); N = w @ w.T; D = (Z0 ** 2) @ w.T + w @ (Z0 ** 2).T - 2 * Z0 @ Z0.T; D = np.where(N > 0, D / np.maximum(N, 1) + .5 / np.maximum(N, 1), np.inf); np.fill_diagonal(D, np.inf); out = np.zeros(Z.shape)
    for j in range(Z.shape[1]):
        E = np.where(W[:, j][None], D, np.inf); ix = np.argsort(E, 1)[:, :k]; g = np.isfinite(np.take_along_axis(E, ix, 1)); out[:, j] = (Z0[ix, j] * g).sum(1) / np.maximum(g.sum(1), 1)
    return out, D
def between(X, W):
    """straight line between the nearest visible cells above and below"""
    t = np.arange(len(X)); return np.stack([np.interp(t, t[W[:, j]], X[W[:, j], j]) for j in range(X.shape[1])], 1)
def fill(X, W):
    """all ways; only visible cells are read. returns ways x n x p"""
    X = np.where(W, X, np.nan); m = np.nanmean(X, 0); s = np.nanstd(X, 0); s = np.where(s > 0, s, 1.); Z = (X - m) / s; Zv = np.where(W, Z, 0); pos = np.nanmin(X) > 0; un = lambda A: A * s + m
    rs = (Zv.sum(1) / (W.sum(1) + 1))[:, None] * np.ones(X.shape); ln, _ = lines(Zv, W); nr, _ = near(Zv, W)
    if pos:
        L = np.where(W, np.log(np.where(W, X, 1)), 0); ml = L.sum(0) / W.sum(0); sl = np.sqrt((np.where(W, L - ml, 0) ** 2).sum(0) / W.sum(0)); sl = np.where(sl > 0, sl, 1.); pw, _ = lines(np.where(W, (L - ml) / sl, 0), W)
        mult = np.exp(two(L, W)); power = np.exp(np.clip(pw * sl + ml, np.where(W, L, np.inf).min(0) - 2, np.where(W, L, -np.inf).max(0) + 2))
    else: mult = two(np.where(W, X, 0), W); power = un(ln)
    out = np.stack([np.broadcast_to(m, X.shape), un(rs), two(np.where(W, X, 0), W), mult, un(fac(Zv, W, 1, 1.)), un(fac(Zv, W, 2, 1.)), un(ln), power, un(nr), between(X, W), between(X.T, W.T).T])
    return np.where(np.isfinite(out), out, m)
def hide(shape, rng, frac=.2, seen=None):
    """hide about a fifth of the visible cells, each column keeps 4 and each row 2 visible"""
    W = np.ones(shape, bool) if seen is None else seen.copy(); cells = np.argwhere(W); rng.shuffle(cells); want = max(1, int(round(frac * len(cells)))); H = np.zeros(shape, bool)
    nr = W.sum(1); nc = W.sum(0)
    for i, j in cells:
        if want == 0: break
        if nr[i] > 2 and nc[j] > 4: H[i, j] = True; nr[i] -= 1; nc[j] -= 1; want -= 1
    return H
def loss(F, X, H, s): return np.minimum(np.abs(F - X)[:, H] / np.broadcast_to(s, X.shape)[H], 3).mean(1)
BUILD = ['squares: row score', 'squares: row + column', 'squares: row x column', 'squares: one factor', 'neighbours: rows', 'bends: rows', 'neighbours: columns', 'follows another column', 'follows another in logs', 'mean link between columns', 'mean signed link', 'nearest row', 'spread of column sizes', 'all positive', 'rows', 'columns']
def build(X, W, rng, k=400):
    """relations among visible cells only; no way of filling is run"""
    n, p = X.shape; Xv = np.where(W, X, np.nan); m = np.nanmean(Xv, 0); s = np.nanstd(Xv, 0); s = np.where(s > 0, s, 1.); Z = (Xv - m) / s; pos = np.nanmin(Xv) > 0
    i = rng.integers(n, size=k); l = rng.integers(n, size=k); a = rng.integers(p, size=k); b = rng.integers(p, size=k); g = (i != l) & (a != b) & W[i, a] & W[i, b] & W[l, a] & W[l, b]; i, l, a, b = i[g], l[g], a[g], b[g]
    med = lambda v: np.median(np.abs(v)) if len(v) else 0.
    def sq(A): return min(4., med(A[i, a] - A[i, b] - A[l, a] + A[l, b]) / (med(np.r_[A[i, a] - A[l, a], A[i, b] - A[l, b]]) + 1e-9))
    f = [sq(Z), sq(Xv), sq(np.log(Xv)) if pos else sq(Xv), min(4., med(Z[i, a] * Z[l, b] - Z[i, b] * Z[l, a]) / (med(np.r_[Z[i, a] * Z[l, b], Z[i, b] * Z[l, a]]) + 1e-9))]
    far = med((Z[i, a] - Z[l, a])) + 1e-9; d1 = (Z[1:] - Z[:-1]); d1 = d1[np.isfinite(d1)]; d2 = Z[2:] - 2 * Z[1:-1] + Z[:-2]; d2 = d2[np.isfinite(d2)]; e1 = Xv[:, 1:] - Xv[:, :-1]; e1 = e1[np.isfinite(e1)]
    f += [min(4., med(d1) / far), min(6., med(d2) / far), min(4., med(e1) / (med(Xv[i, a] - Xv[i, b]) + 1e-9))]
    Zv = np.where(W, Z, 0); _, r = lines(Zv, W)
    if pos: L = np.where(W, np.log(np.where(W, X, 1)), 0); ml = L.sum(0) / W.sum(0); _, rl = lines(np.where(W, L - ml, 0), W)
    else: rl = r
    C = np.corrcoef(Zv.T); C = np.nan_to_num(C[np.triu_indices(p, 1)]); _, D = near(Zv, W); D = np.sqrt(np.where(np.isfinite(D), D, np.nan)); with_ = np.nanmin(D, 1)
    am = np.abs(m); f += [r.mean(), rl.mean(), np.abs(C).mean(), C.mean(), np.nanmedian(with_) / (np.nanmedian(D) + 1e-9), min(20., np.log((am.max() + 1e-9) / (np.median(am) + 1e-9))), float(pos), n, p]
    return np.nan_to_num(np.array(f, float))
LOOK = ['rows', 'columns', 'decimals', 'spread of decimals', 'percent signs', 'whole numbers', 'all positive', 'all under 1', 'all under 100', 'typical size', 'largest size', 'headers with numbers', 'length of headers']
def look(rec):
    """what one sees without comparing cells: size, format, sizes of numbers; the words are handled separately"""
    raw = [c for r in rec['raw'] for c in r]; X = rec['X']; dec = np.array([len(c.split('.')[1].rstrip('% $*}')) if '.' in c else 0 for c in raw])
    return np.array([*X.shape, dec.mean(), dec.std(), np.mean(['%' in c for c in raw]), np.mean(dec == 0), X.min() > 0, np.abs(X).max() <= 1, np.abs(X).max() <= 100, np.log10(np.median(np.abs(X)) + 1e-6), np.log10(np.abs(X).max() + 1e-6), np.mean([bool(re.search(r'\d', h)) for h in rec['head']]), np.mean([len(h) for h in rec['head']])], float)
