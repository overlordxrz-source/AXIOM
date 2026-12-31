"""Reviewer's own program. +1/-1 tries, d on (-1,1). Stage 1: backward recursion for the best stopping region.
Stage 2 (other method): walk the region forward for each fixed d, giving tries and loss separately, per question."""
import numpy as np
from numpy.polynomial.legendre import leggauss
from scipy.special import gammaln
GX, GW = leggauss(12)
def nodes(cuts=(), lo=1e-7, r=1.45):
    e = [0, lo]
    while e[-1] * r < 1: e.append(e[-1] * r)
    e = np.array(sorted(set(e) | {1.} | {c for c in cuts if 0 < c < 1})); a, b = e[:-1, None], e[1:, None]
    return ((b - a) / 2 * GX + (a + b) / 2).ravel(), ((b - a) / 2 * GW).ravel()
def rows(n, h, x, wp, wm):
    lb = gammaln(n + 1) - gammaln(h + 1) - gammaln(n - h + 1) - n * np.log(2); u, v = np.log1p(x), np.log1p(-x); out = []
    for q in np.array_split(np.arange(len(h)), max(1, len(h) // 300)):
        H, T, k = h[q, None], n - h[q, None], lb[q, None]; P = np.exp(k + H * u + T * v) * wp; M = np.exp(k + H * v + T * u) * wm
        out.append([M @ x, P @ x, P.sum(1) + M.sum(1)])   # loss if '+' chosen, loss if '-' chosen, weight
    return np.concatenate([np.array(o) for o in out], axis=1)
def solve(c, p, f, cuts=(), far=8., wide=7., keep=False):
    """p(d): chance of this answer; f density. returns bill (loss + c*tries) of this answer, and region"""
    x, w = nodes(cuts); wp, wm = p(x) * f(x) * w, p(-x) * f(-x) * w; N = int(far * c ** (-2 / 3)); lo_, hi_ = np.zeros(N + 1, int), np.full(N + 1, -1); n = N; V = None
    while n > 0:
        half = int(wide * np.sqrt(n) / 2) + 3; m = min(n, max(10, half // 2)); a, b = max(0, n // 2 - half - m), min(n, n // 2 + half + m); h = np.arange(a, b + 1.)
        A = rows(n, h, x, wp, wm); v = np.minimum(A[0], A[1])
        if V is not None:
            i, j = max(a, v0), min(b, v0 + len(V) - 1); v[i - a:j - a + 1] = V[i - v0:j - v0 + 1]
        V = v
        for k in range(n - 1, n - m - 1, -1):
            u = h[1:] / (k + 1); A = A[:, 1:] * u + A[:, :-1] * (1 - h[:-1] / (k + 1)); go = c * A[2] + V[1:] * u + V[:-1] * (1 - h[:-1] / (k + 1)); h = h[:-1]; s = np.minimum(A[0], A[1]); V = np.minimum(go, s)
            if keep:
                z = np.flatnonzero(go < s)
                if len(z): lo_[k], hi_[k] = h[z[0]], h[z[-1]]
        v0 = int(h[0]); n -= m
    return (float(V[0]), lo_, hi_) if keep else float(V[0])
def walk(lo, hi, d):
    """for each d: expected tries and chance of ending on the '-' side, following the region (interval lo..hi heads continue)"""
    d = np.asarray(d); up = (1 + d) / 2; last = np.flatnonzero(hi >= lo).max() if (hi >= lo).any() else -1; tries = np.zeros(len(d)); minus = np.zeros(len(d)); P = np.ones((len(d), 1)); a = 0  # heads a..a+len-1 at row n
    if last < 0: return tries, minus + np.nan
    for n in range(last + 2):
        l, u = lo[n] if n <= last else 1, hi[n] if n <= last else 0
        if l > u: stop = P; h = np.arange(a, a + P.shape[1]); minus += P[:, 2 * h < n].sum(1) + .5 * P[:, 2 * h == n].sum(1); break
        i, j = max(l - a, 0), min(u - a, P.shape[1] - 1); minus += P[:, :i].sum(1); Q = P[:, i:j + 1]; tries += Q.sum(1); a = a + i
        P = np.zeros((len(d), Q.shape[1] + 1)); P[:, 1:] = Q * up[:, None]; P[:, :-1] += Q * (1 - up)[:, None]
    return tries, minus
flat = lambda d: 0 * d + .5
peak = lambda d: 1 - np.abs(d)
one = lambda d: 0 * d + 1.
def lead(k, C): return lambda d: (1 + C * np.sign(d) * np.abs(d) ** k) / 2
