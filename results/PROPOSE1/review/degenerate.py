"""How often are the made operations degenerate, and do the two families overlap?"""
from rules import *
from collections import Counter
def cls_(A):
    m = len(A); a, b = np.meshgrid(np.arange(m), np.arange(m), indexing='ij')
    if (A == A[0]).all() or (A == A[:, :1]).all():
        return 'projection' if (A == a).all() or (A == b).all() else 'depends on one input'
    rows = len(np.unique(A, axis=0)); cols = len(np.unique(A, axis=1), )
    if len(np.unique(A)) == 2: return 'two values only'
    return 'both inputs'
def tabs(fam, n, seed):
    r = np.random.default_rng(seed); out = []
    while len(out) < n:
        m = int(r.integers(4, 7)); t = fam(r, m)
        if len(np.unique(t)) > 1: out.append((m, t))
    return out
# worlds actually used: seeds 500-519
from multiprocessing import Pool
def go(seed):
    r = np.random.default_rng(seed); met = set(); out = []
    for i in range(25):
        w = Made(r, met, formula if i < 20 else foreign); m = round(w.N ** (1 / 3)); xy = {}; k = 0
        for x in range(w.N): xy[tuple(w.V[:2, x])] = x
        deg = 0
        for o in range(3):
            A = np.array([[w.V[TAB[o, 0, 1], xy[a, b]] for b in range(m)] for a in range(m)]); deg += cls_(A) in ('projection', 'depends on one input')
        out.append((deg, w.goal, w.N, len(np.unique(w.true))))
    return out
if __name__ == '__main__':
    N = 6000; A, B = tabs(formula, N, 1), tabs(foreign, N, 2)
    for n, X in (('formula', A), ('foreign', B)): c = Counter(cls_(t) for _, t in X); print(n, {k: round(v / N, 3) for k, v in c.most_common()}, 'symmetric', round(np.mean([(t == t.T).all() for _, t in X]), 3), 'distinct tables', len({(m, t.tobytes()) for m, t in X}))
    SA = {(m, t.tobytes()) for m, t in A}; print('foreign operations that also occur as a formula of the first family:', round(np.mean([(m, t.tobytes()) in SA for m, t in B]), 3), '; first family among foreign:', round(np.mean([(m, t.tobytes()) in {(m_, t_.tobytes()) for m_, t_ in B} for m, t in A[:800]]), 3))
    with Pool(6) as P: Z = np.array(P.map(go, range(500, 520), 1)); z = np.load('../deciding.npz'); b = lambda a: z[a][:, :, 1] + z[a][:, :, 3]
    for n, s in (('worlds 11-20', slice(10, 20)), ('other family', slice(20, 25))):
        D = Z[:, s, 0].ravel(); x, y = b('kinds')[:, s].ravel(), b('random within size')[:, s].ravel()
        for d in range(4):
            q = D == d
            if q.any(): print(n, 'operations that ignore an input:', d, 'worlds', q.sum(), 'kinds/random geomean', round(float(np.exp(np.log(x[q] / y[q]).mean())), 2), 'mean bill random', round(y[q].mean()), 'share of bill', round(y[q].sum() / y.sum(), 2))
    # exclusion rate: how many made worlds have under 1,000 connections
    r = np.random.default_rng(5); c = []
    for fam in (formula, foreign):
        n = 0
        for _ in range(150):
            m = int(r.integers(4, 7)); A = []
            while len(A) < 3:
                t = fam(r, m)
                if len(np.unique(t)) > 1: A.append(t)
            X = np.array(list(product(range(m), repeat=3))).T; V = np.zeros((T, m ** 3), np.int8); V[:3] = X
            for k in (1, 2, 3):
                for o in range(3): q = np.arange(start[k], start[k + 1]); q = q[OP[q] == o]; V[q] = A[o][V[L[q]], V[R[q]]]
            n += T - len(np.unique(V, axis=0)) < 1000
        print(fam.__name__, 'left out for having under 1,000 connections:', n, 'of 150')
