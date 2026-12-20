"""Regression tests from the ChatGPT audit of 2026-12-19 (finding 4): the few-example fitter must be judged by the same pipeline that makes the predictions."""
import sys, pathlib, os, numpy as np
os.chdir(pathlib.Path(__file__).resolve().parents[1]); sys.path[:0] = ['experiments/x12', 'experiments/x11']
import align as A
def data(seed, k, p=6): r = np.random.default_rng(seed); x = r.uniform(.05, .95, (k + 40, 3)); W = r.normal(size=(3, p)); f = np.tanh(x @ W) + .05 * r.normal(size=(k + 40, p)); return r, x[:k], x[k:], f[:k], f[k:]
def test_loo_equals_explicit_refits():
    for seed in range(5):
        for k in (4, 8, 16):
            _, kx, _, kf, _ = data(seed, k)
            for l in A.LG:
                e = np.stack([kx[i] - A.ridge(np.delete(kf, i, 0), np.delete(kx, i, 0), kf[i:i + 1], l)[0] for i in range(k)]); assert np.allclose(A.loo(kf, kx, l), e, atol=1e-7)
def test_audit_example():
    f = np.array([-3., -2., -1., 0.])[:, None] / 3; y = np.array([.1, .9, .9, .9])[:, None]; s = [(A.loo(f, y, l) ** 2).mean() for l in A.LG]; x = [np.mean([(A.ridge(np.delete(f, i, 0), np.delete(y, i, 0), f[i:i + 1], l) - y[i]) ** 2 for i in range(4)]) for l in A.LG]; assert np.allclose(s, x)
def brute(bases, feats, kx, kf, kb):
    """the same choice by explicit refits of everything in every fold"""
    k = len(kx); best = (9e9, None); ix = np.arange(k)
    def sym(b, keep): return min(range(48), key=lambda j: ((A.act(A.H[j], b[keep]) - kx[keep]) ** 2).sum() / .06 + (np.log(47) if j else 0))
    def pred(n, m, l, keep, b, f):
        if n is None: return A.ridge(kf[m][keep], kx[keep], f[m], l)
        h = A.H[sym(kb[n], keep)]; z = A.act(h, b); return z if m is None else z + A.ridge(kf[m][keep], kx[keep] - A.act(h, kb[n][keep]), f[m], l)
    for n in (*bases, None):
        for m in (None, *feats):
            if (n is None and m is None) or (m and k < 4): continue
            for l in (A.LG if m else (0,)):
                s = np.mean([((pred(n, m, l, np.delete(ix, i), kb[n][i:i + 1] if n else None, {q: v[i:i + 1] for q, v in kf.items()}) - kx[i]) ** 2).mean() for i in range(k)])
                if s < best[0] - 1e-12: best = (s, (n, m, l))
    n, m, l = best[1]; return pred(n, m, l, ix, bases[n] if n else None, feats)
def test_shot_equals_brute_force():
    for seed in range(6):
        for k in (1, 2, 4, 8):
            r, kx, x, kf, f = data(seed, k); h = A.H[r.integers(48)]; sd = r.choice([.03, .15, .3]); u = lambda q: A.act(h, q) + sd * r.normal(size=q.shape); B, KB = {}, {}
            for n in 'ab': B[n], KB[n] = u(x), u(kx)
            F, KF = dict(one=f, two=f ** 2), dict(one=kf, two=kf ** 2); assert np.allclose(A.shot(B, F, kx, KF, KB), brute(B, F, kx, KF, KB), atol=1e-6)
