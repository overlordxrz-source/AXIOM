"""Astra Prop 1 second sentence: 'One optimal policy reads all of P in any order before looking at the values.
One decision then fixes every remaining query.' Test on discretised F010 (full t grid, original weights):
two-round value = max over P-value classes of min over S (|S| = K-|P|) of max over the class of leaf(fibre of P∪S).
Compare with the fully adaptive optimum A from the repo's generic() solver. Control: a wrong first batch (P shifted by one)."""
import sys, json, numpy as np
sys.path.insert(0, 'experiments')
from itertools import combinations
from f024_saddle import generic
from f025_fakes import build_full
def fibre_loss(X, C, Q):
    sub = X[:, list(Q)]; uniq, inv = np.unique(sub, axis=0, return_inverse=True); inv = inv.reshape(-1)
    vals = np.array([int(C[inv == u].max(axis=0).min(axis=1).max()) for u in range(len(uniq))]); return vals[inv]
def two_round(n, K, X, C, P):
    rest = [i for i in range(n) if i not in P]; Ss = list(combinations(rest, K - len(P)))
    L = {S: fibre_loss(X, C, tuple(sorted(P + S))) for S in Ss}
    sub = X[:, list(P)]; uniq, inv = np.unique(sub, axis=0, return_inverse=True); inv = inv.reshape(-1)
    return max(min(int(L[S][inv == u].max()) for S in Ss) for u in range(len(uniq)))
for n, K, g in [(4, 2, 8), (4, 3, 8), (5, 2, 8), (5, 3, 8), (5, 4, 8), (6, 4, 8), (6, 5, 6), (5, 3, 12)]:
    X, C = build_full(n, g); X = np.array(X, dtype=np.int64)
    leaf = lambda m: int(C[m].max(axis=0).min(axis=1).max()) if m.any() else 0
    A, M, N = generic(n, X, leaf, K)
    P = tuple(sorted(p - 1 for p in set(range(K, 0, -2))))
    wrongP = tuple(sorted(min(p + 1, n - 1) for p in P)) if len(set(min(p + 1, n - 1) for p in P)) == len(P) else None
    out = dict(n=n, K=K, g=g, A=int(A), fixed_N=int(N), P=[p + 1 for p in P], two_round_P=two_round(n, K, X, C, P))
    if wrongP: out.update(wrongP=[p + 1 for p in wrongP], two_round_wrong=two_round(n, K, X, C, wrongP))
    out['claim_holds'] = out['two_round_P'] == out['A']; print(json.dumps(out), flush=True)
