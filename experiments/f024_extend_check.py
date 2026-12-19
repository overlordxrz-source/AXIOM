"""Check F024's 'saddle explains every zero-gain cell' beyond its computed cells: independent weights (BOX) and ORD,
graphs G1, G2, K = 2 at odd g in {3,5,7}, and K = 3 at g in {2,3,4}."""
import sys, json, itertools
import numpy as np
sys.path.insert(0, 'experiments')
from f024_saddle import generic
from f023_graphs import GRAPHS, setup
for name in ('G1', 'G2'):
    E, P, Q = setup(name)
    for coupling in ('BOX', 'ORD'):
        for K, gs in ((2, (3, 5, 7)), (3, (2, 3, 4))):
            for g in gs:
                W = np.array(list(itertools.product(range(g + 1), repeat=len(E))), dtype=np.int64)
                if coupling == 'ORD':
                    for route in GRAPHS[name][1][:2]:
                        for x, y in zip(route, route[1:]): W = W[W[:, E.index(x)] <= W[:, E.index(y)]]
                lens = W @ P.T; reg = lens - lens.min(axis=1, keepdims=True)
                a, M, N = generic(len(E), W, (lambda mk: int(reg[mk].max(axis=0).min()) if mk.any() else 0), K)
                print(json.dumps(dict(graph=name, coupling=coupling, K=K, g=g, A=a, M=M, N=N, gain=a < N, saddle=M == N)), flush=True)
