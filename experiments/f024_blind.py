"""F024 blind step: new couplings on the bridge graph G2 (K=2). Phase 'MN' computes only M and N (no adaptive
search). Phase 'A' computes A. Couplings: CROSS (a1<=b1 and a2<=b2), NEAR (|a1-b1| <= g/4), PAIR (a1 = b2),
CAP (each route's total <= g)."""
import sys, json, itertools
import numpy as np
sys.path.insert(0, 'experiments')
from f023_graphs import setup
from f024_saddle import generic
from itertools import combinations


def inputs(coupling, g):
    E, P, Q = setup('G2'); ix = {e: i for i, e in enumerate(E)}
    W = np.array(list(itertools.product(range(g + 1), repeat=len(E))), dtype=np.int64)
    if coupling == 'CROSS': W = W[(W[:, ix['a1']] <= W[:, ix['b1']]) & (W[:, ix['a2']] <= W[:, ix['b2']])]
    elif coupling == 'NEAR': W = W[np.abs(W[:, ix['a1']] - W[:, ix['b1']]) * 4 <= g]
    elif coupling == 'PAIR': W = W[W[:, ix['a1']] == W[:, ix['b2']]]
    elif coupling == 'CAP': W = W[(W[:, ix['a1']] + W[:, ix['a2']] <= g) & (W[:, ix['b1']] + W[:, ix['b2']] <= g)]
    lens = W @ P.T; reg = lens - lens.min(axis=1, keepdims=True)
    return E, W, (lambda mk: int(reg[mk].max(axis=0).min()) if mk.any() else 0)


def MN(coupling, g, K=2):
    E, W, leaf = inputs(coupling, g)
    stack = []
    for S in combinations(range(len(E)), K):
        uniq, inv = np.unique(W[:, list(S)], axis=0, return_inverse=True)
        vals = np.array([leaf(inv.reshape(-1) == u) for u in range(len(uniq))]); stack.append(vals[inv.reshape(-1)])
    st = np.stack(stack)
    return int(st.min(axis=0).max()), int(st.max(axis=1).min())


if __name__ == '__main__':
    phase = sys.argv[1]
    for c in ('CROSS', 'NEAR', 'PAIR', 'CAP'):
        for g in (4, 8):
            if phase == 'MN':
                M, N = MN(c, g); print(json.dumps(dict(coupling=c, g=g, M=M, N=N)), flush=True)
            else:
                E, W, leaf = inputs(c, g); a, M, N = generic(len(E), W, leaf, 2)
                print(json.dumps(dict(coupling=c, g=g, A=a, M=M, N=N)), flush=True)
