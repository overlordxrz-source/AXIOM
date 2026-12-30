"""Reviewer's own judge. Exact chances where possible: for a pair of chains with c differing objects among the n of a kind, m further objects catch it with 1 - C(n-s-c,m)/C(n-s,m).
Only the choice of the s starting objects is drawn (T draws per home kind). No sampling of pairs, no drawn 'other' object: averaged over all."""
import numpy as np, pickle, sys
from scipy.special import gammaln
M = np.array([1, 2, 5, 10, 20, 50])
def lc(n, k): return np.where((k >= 0) & (n >= k), gammaln(n + 1.) - gammaln(k + 1.) - gammaln(np.maximum(n - k, 0) + 1.), -np.inf)
def load(S, w, half=''):
    d = pickle.load(open(f'{S}/cache{half}.pkl', 'rb'))[w]; O, first, inv = np.unique(d['code'], axis=0, return_index=True, return_inverse=True); return d, O, inv.ravel()
def counts(O, kind):
    ks = list(dict.fromkeys(kind)); I, J = np.triu_indices(len(O), 1); C = np.zeros((len(I), len(ks)), np.int32)
    for a, k in enumerate(ks):
        for j in np.flatnonzero(kind == k): C[:, a] += O[I, j] != O[J, j]
    return ks, I, J, C, np.array([(kind == k).sum() for k in ks])
def worth(o, h):
    y = np.interp(o, np.r_[0, h], np.r_[0, np.log2(M) + 1]); return y if y < 1 else 2 ** (y - 1)
def starts(O, kind, ks, I, J, C, n, s, T, r, keep=None):
    """per start: home index, pairs, catch by one object of every kind (nan for home), catch by M home objects"""
    out = []; tab = {}
    for a in range(len(ks)):
        by = np.flatnonzero(kind == ks[a]); c = np.arange(n[a] + 1); tab[a] = np.stack([1 - np.exp(lc(n[a] - s - c, m) - lc(np.array(n[a] - s), m)) for m in M], 1)
    for t in range(T):
        for a in range(len(ks)):
            by = np.flatnonzero(kind == ks[a]); c = r.permutation(by)[:s]; q = np.arange(len(I)) if keep is None else keep
            for j in c: q = q[O[I[q], j] == O[J[q], j]]
            out.append((a, len(q), np.where(np.arange(len(ks)) == a, np.nan, (C[q] / n).mean(0)) if len(q) else np.full(len(ks), np.nan), tab[a][C[q, a]].mean(0) if len(q) else np.full(len(M), np.nan)))
    return out
def summary(st, sel=None, weight='start', others=None):
    a = np.array([x[0] for x in st]); p = np.array([x[1] for x in st]); K = np.array([x[2] for x in st]); H = np.array([x[3] for x in st]); ok = p > 0
    if sel is not None: ok &= np.isin(a, sel)
    if others is not None:
        K = K.copy(); K[:, [i for i in range(K.shape[1]) if i not in others]] = np.nan; ok &= ~np.isnan(K).all(1)
    if not ok.any(): return None
    w = np.ones(ok.sum()) if weight == 'start' else p[ok].astype(float); o = np.nanmean(K[ok], 1); h = (H[ok] * w[:, None]).sum(0) / w.sum(); o = (o * w).sum() / w.sum(); return o, h, worth(o, h), ok.sum(), ok.mean()
if __name__ == '__main__':
    S = sys.argv[1]; r = np.random.default_rng(7)
    for w in ('lines', 'bytes', 'orders', 'tables'):
        d, O, inv = load(S, w); kind = d['kind']; ks, I, J, C, n = counts(O, kind); print('=====', w, 'pairs of chains', len(I), 'kinds', dict(zip(map(str, ks), n.tolist())))
        for s, T in ((3, 40), (5, 150), (10, 60), (30, 100)):
            st = starts(O, kind, ks, I, J, C, n, s, T, r)
            for wt in ('start', 'pair'):
                x = summary(st, weight=wt); print(f'  start {s:>2} weight per {wt:<5} other {x[0]:.3f} home', ' '.join(f'{m}:{v:.2f}' for m, v in zip(M, x[1])), f'worth {x[2]:.1f}; starts with survivors {x[4]:.2f}')
            if s in (5, 30):
                print('      per home (share of starts with survivors, mean pairs, one other, one home, worth):', '; '.join(f"{ks[a]} {np.mean([y[1] > 0 for y in st if y[0] == a]):.2f} {np.mean([y[1] for y in st if y[0] == a]):.0f} " + (lambda x: f'{x[0]:.2f} {x[1][0]:.2f} w={x[2]:.1f}' if x else '-')(summary(st, [a])) for a in range(len(ks))))
                print('      worth per pair, rows home, columns other:', ks)
                for a in range(len(ks)): print('        ', f'{ks[a]:>6}', ' '.join('   -  ' if a == b or not (x := summary(st, [a], others=[b])) else f'{x[2]:6.1f}' for b in range(len(ks))))
