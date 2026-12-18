"""F023 amendment 1: shortest paths with probes on small graphs (G1 two routes, G2 bridge), budget K in {2,3},
worst-case regret, weights 0..g. Closed-form leaf loss as in f023_sp_probe.py; general K by recursion.
Usage: python f023_graphs.py GRAPH K g   |   python f023_graphs.py check GRAPH"""
import sys, json, time, itertools, random
from fractions import Fraction as Fr
from functools import lru_cache
import numpy as np

GRAPHS = {
    'G1': (['a1', 'a2', 'b1', 'b2'], [['a1', 'a2'], ['b1', 'b2']]),
    'G2': (['a1', 'a2', 'b1', 'b2', 'c'], [['a1', 'a2'], ['b1', 'b2'], ['a1', 'c', 'b2']]),
}


def setup(name):
    E, Ps = GRAPHS[name]
    P = np.zeros((len(Ps), len(E)), dtype=np.int64)
    for i, p in enumerate(Ps):
        for e in p: P[i, E.index(e)] = 1
    return E, P, 1 - P


def make(name, g):
    E, P, Q = setup(name)

    def leaf(probes):
        lo = np.zeros(len(E), dtype=np.int64); hi = np.full(len(E), g, dtype=np.int64)
        for e, v in probes: lo[e] = hi[e] = v
        return int(((P * hi) @ Q.T - (Q * lo) @ P.T).max(axis=1).min())

    @lru_cache(maxsize=None)
    def V(probes, k):   # probes: sorted tuple of (edge, value)
        best = leaf(probes)
        if k == 0 or best == 0: return best
        done = {e for e, _ in probes}
        for e in range(len(E)):
            if e in done: continue
            best = min(best, max(V(tuple(sorted(probes + ((e, v),))), k - 1) for v in range(g + 1)))
        return best
    return E, P, leaf, V


def run(name, K, g):
    E, P, leaf, V = make(name, g)
    A = V((), K)
    firstval = {e: max(V(((e, v),), K - 1) for v in range(g + 1)) for e in range(len(E))}
    firsts = [e for e in firstval if firstval[e] == A]
    N = min(max(leaf(tuple(zip(S, vals))) for vals in itertools.product(range(g + 1), repeat=K))
            for S in itertools.combinations(range(len(E)), K))
    shape = {}
    for e1 in firsts:
        br = []
        for v in range(g + 1):
            opts = {e2: max(V(tuple(sorted(((e1, v), (e2, w)))), K - 2) for w in range(g + 1)) for e2 in range(len(E)) if e2 != e1}
            b = min(opts.values()); br.append(sorted(E[k] for k, x in opts.items() if x == b))
        sw = [v for v in range(1, g + 1) if br[v] != br[v - 1]]
        shape[E[e1]] = dict(n_switches=len(sw), segments=[[str(Fr(v, g)), br[v]] for v in [0] + sw])
    return dict(graph=name, K=K, g=g, A=str(Fr(A, g)), N=str(Fr(N, g)), ratio=A / N if N else None,
                first_probes=[E[e] for e in firsts], shape=shape)


def check(name, trials=300, seed=2):
    g = 2; E, P, leaf, _ = make(name, g); rng = random.Random(seed); bad = 0
    for _ in range(trials):
        k = rng.randrange(0, len(E)); S = rng.sample(range(len(E)), k); vals = [rng.randrange(g + 1) for _ in S]
        free = [e for e in range(len(E)) if e not in S]
        W = np.array(list(itertools.product(range(g + 1), repeat=len(free))), dtype=np.int64).reshape(-1, len(free))
        full = np.zeros((len(W), len(E)), dtype=np.int64); full[:, free] = W
        for e, v in zip(S, vals): full[:, e] = v
        lens = full @ P.T
        bad += int((lens - lens.min(axis=1, keepdims=True)).max(axis=0).min()) != leaf(tuple(zip(S, vals)))
    return dict(graph=name, trials=trials, mismatches=bad)


if __name__ == '__main__':
    if sys.argv[1] == 'check':
        print(json.dumps(check(sys.argv[2])))
    else:
        t = time.time(); r = run(sys.argv[1], int(sys.argv[2]), int(sys.argv[3])); r['secs'] = round(time.time() - t, 1)
        print(json.dumps(r), flush=True)
