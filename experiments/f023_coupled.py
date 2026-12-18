"""F023 amendment 2: shortest paths with probes, coupled weights, brute force over consistent weight vectors.
Couplings: BOX (none; control), ORD (nondecreasing along each route), SUM (total weight fixed).
Loss: worst-case regret. Values A (adaptive, K=2) and N (fixed pair); second-probe policy shape.
Usage: python f023_coupled.py GRAPH COUPLING g"""
import sys, json, itertools, time
from fractions import Fraction as Fr
import numpy as np
sys.path.insert(0, 'experiments')
from f023_graphs import GRAPHS, setup


def run(name, coupling, g, K=2):
    E, P, Q = setup(name)
    W = np.array(list(itertools.product(range(g + 1), repeat=len(E))), dtype=np.int64)
    if coupling == 'ORD':
        for route in GRAPHS[name][1][:2]:
            for a, b in zip(route, route[1:]):
                W = W[W[:, E.index(a)] <= W[:, E.index(b)]]
    elif coupling == 'SUM':
        W = W[W.sum(1) == g * len(E) // 2]
    lens = W @ P.T
    reg = lens - lens.min(axis=1, keepdims=True)          # regret of each path on each weight vector

    def leaf(mask):
        return int(reg[mask].max(axis=0).min()) if mask.any() else 0

    def after(mask, k):  # best worst-case loss with k more probes
        best = leaf(mask)
        if k == 0 or best == 0: return best
        for e in range(len(E)):
            vals = np.unique(W[mask, e])
            if len(vals) <= 1: continue
            best = min(best, max(after(mask & (W[:, e] == v), k - 1) for v in vals))
        return best
    full = np.ones(len(W), dtype=bool)
    A = after(full, K)
    N = min(max(leaf(full & (W[:, a] == va) & (W[:, b] == vb)) for va in range(g + 1) for vb in range(g + 1))
            for a, b in itertools.combinations(range(len(E)), 2))
    firstval = {e: max(after(full & (W[:, e] == v), K - 1) for v in np.unique(W[:, e])) for e in range(len(E))}
    firsts = [e for e in firstval if firstval[e] == A]
    shape = {}
    for e1 in firsts[:2]:
        br = []
        for v in np.unique(W[:, e1]):
            m = full & (W[:, e1] == v)
            opts = {e2: max(leaf(m & (W[:, e2] == w)) for w in np.unique(W[m, e2])) for e2 in range(len(E)) if e2 != e1}
            b = min(opts.values()); br.append((str(Fr(int(v), g)), sorted(E[k] for k, x in opts.items() if x == b)))
        segs = [br[0]] + [br[i] for i in range(1, len(br)) if br[i][1] != br[i - 1][1]]
        shape[E[e1]] = dict(n_switches=len(segs) - 1, segments=segs)
    return dict(graph=name, coupling=coupling, g=g, inputs=len(W), A=str(Fr(A, g)), N=str(Fr(N, g)),
                ratio=A / N if N else None, first_probes=[E[e] for e in firsts], shape=shape)


if __name__ == '__main__':
    t = time.time(); r = run(sys.argv[1], sys.argv[2], int(sys.argv[3])); r['secs'] = round(time.time() - t, 1)
    print(json.dumps(r), flush=True)
