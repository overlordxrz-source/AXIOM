"""POST HOC on F028 (new file; F028 files untouched): near-optimality with a one-input certificate.
For each transferred policy: V, and lb = max over the inputs of its worst leaf of min_S L(fibre_S(x)) (a valid lower
bound on A). Certified ratio V/lb. Expected tries (random order) to a policy certified within 1+eps, and the cost in
rows: tries*|X| + witness rows, against exact C(n,2)|X|."""
import sys, json, itertools
from math import comb
import numpy as np
sys.path.insert(0, 'experiments')
from f028_transfer import CELLS, table, M_and_witness, optimal_tree, tree_value, G
D = {}
for nm in ('S_F', 'S_C', 'S_S', 'T1', 'T2', 'T3'):
    X, leaf = CELLS[nm](); L, cnt = table(X, leaf); M, lb, wc = M_and_witness(X, L, cnt); D[nm] = (X, L, lb, wc, optimal_tree(L))
for s, t in [('S_F', 'T1'), ('S_F', 'T2'), ('S_C', 'T3'), ('S_C', 'T2'), ('S_F', 'T3'), ('S_S', 'T1'), ('S_S', 'T2')]:
    Xs, _, _, _, (val, i0s, brs) = D[s]; X, L, lbv, wc, (A, _, _) = D[t]; ns, nt = Xs.shape[1], X.shape[1]
    rec = []
    for sig in itertools.permutations(range(nt), ns):
        for flip in (0, 1):
            br = [sig[brs[(G - w) if flip else w]] for w in range(G + 1)]; i0 = sig[i0s]
            V, (v, w) = tree_value(L, i0, br)
            cls = np.where((X[:, i0] == v) & (X[:, br[v]] == w))[0]
            rec.append((V, int(lbv[cls].max()), int(wc[cls].sum())))
    out = dict(source=s, target=t, A=A, maps=len(rec))
    for eps in (0.0, 0.25, 0.5):
        good = [r for r in rec if r[1] > 0 and r[0] <= (1 + eps) * r[1]]
        c = len(good); Et = (len(rec) + 1) / (c + 1)
        wmean = np.mean([r[2] for r in rec])
        cost = Et * (len(X) + wmean) if c else None
        out[f'eps{eps}'] = dict(certified=c, true_ratio_max=round(max((r[0] / A for r in good), default=0), 3),
                                E_tries=round(Et, 1), cost_over_exact=None if cost is None else round(cost / (comb(nt, 2) * len(X)), 2))
    print(json.dumps(out))
