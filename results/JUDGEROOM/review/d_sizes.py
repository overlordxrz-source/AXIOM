"""Is the learned check better on terms it has met? Same sizes compared: only pairs of two terms with three operations; both terms met in the history / neither met."""
import sys, os, numpy as np
sys.dont_write_bytecode = True
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H)
import a_worlds as A; E = A.E
from multiprocessing import Pool
def ops(t): return 0 if isinstance(t, int) else 1 + ops(t[1]) + ops(t[2])
def job(a):
    w, seed = a; D, T, P, N, U = E.world(w, seed); pr = A.terms(seed); h = E.SUPPLY; r = np.random.default_rng(5); f = ~T[h:]; z = np.array([(ops(a), ops(b)) for a, b in pr[h:]]); big = f & (z == 3).all(1); small = f & (z.sum(1) <= 3); out = []
    for n in (10, 30, 100):
        for q in range(6):
            o = r.permutation(h); o = o[:int(np.searchsorted(np.cumsum(T[o]), n)) + 1]; S = E.short_check(U[o][~T[o]]); F = (~T[o]).sum(); miss = ~U[h:][:, S].any(1); H_ = {t for i in o for t in pr[i]}; k = np.array([(a in H_) + (b in H_) for a, b in pr[h:]])
            out.append((n, len(S) / F, miss[f].mean(), miss[small].mean(), miss[big].mean(), miss[big & (k == 2)].mean() if (big & (k == 2)).sum() > 200 else np.nan, miss[big & (k == 0)].mean()))
    return out
if __name__ == '__main__':
    import d_sizes as M
    with Pool(6) as p: R = np.array(p.map(M.job, [(w, 211 + i) for i, w in enumerate(E.WORLDS['deciding'])], 1))
    for i, n in enumerate((10, 30, 100)):
        x = np.nanmean(R[:, i * 6:i * 6 + 6].reshape(-1, 7), 0); print(f'after {n} finds: s/F {x[1]:.5f} | slip all {x[2]:.5f}, short pairs {x[3]:.5f}, two terms of three operations {x[4]:.5f}: both terms met {x[5]:.5f}, neither met {x[6]:.5f}')
