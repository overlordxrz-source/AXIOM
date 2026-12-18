"""F023: shortest paths with probes on the 3x3 node lattice (6 monotone paths, 12 edges), budget K=2, worst-case
regret (preregistration F023.md). Weights are integers 0..g (scale 1/g). Leaf loss in closed form:
L = min_r max_r' [sum_{e in r minus r'} hi_e - sum_{e in r' minus r} lo_e].
Usage: python f023_sp_probe.py g        (prints one JSON line)
       python f023_sp_probe.py check    (S6: closed form vs brute-force enumeration at g=2)"""
import sys, json, time, itertools, random
from fractions import Fraction as Fr
import numpy as np

EDGES = [('h', r, c) for r in range(3) for c in range(2)] + [('v', r, c) for r in range(2) for c in range(3)]
EI = {e: i for i, e in enumerate(EDGES)}


def paths():
    out = []
    for moves in set(itertools.permutations('RRDD')):
        r = c = 0; es = []
        for m in moves:
            if m == 'R': es.append(EI[('h', r, c)]); c += 1
            else: es.append(EI[('v', r, c)]); r += 1
        out.append(sorted(es))
    return sorted(out)


PATHS = paths()
P = np.zeros((len(PATHS), len(EDGES)), dtype=np.int64)
for i, p in enumerate(PATHS):
    P[i, p] = 1
Q = 1 - P


def leaf(lo, hi):
    M1 = (P * hi) @ Q.T          # [r, r'] sum_{e in r \ r'} hi_e
    M2 = (Q * lo) @ P.T          # [r, r'] sum_{e in r' \ r} lo_e
    return int((M1 - M2).max(axis=1).min())


def state(g, probes):
    lo = np.zeros(len(EDGES), dtype=np.int64); hi = np.full(len(EDGES), g, dtype=np.int64)
    for e, v in probes:
        lo[e] = hi[e] = v
    return lo, hi


def run(g):
    E = len(EDGES)
    first_val = {}; branch = {}
    for e1 in range(E):
        worst = 0; br = []
        for v1 in range(g + 1):
            opts = {}
            for e2 in range(E):
                if e2 == e1: continue
                opts[e2] = max(leaf(*state(g, [(e1, v1), (e2, v2)])) for v2 in range(g + 1))
            b = min(opts.values()); br.append(sorted(k for k, x in opts.items() if x == b)); worst = max(worst, b)
        first_val[e1] = worst; branch[e1] = br
    A = min(first_val.values()); firsts = [e for e in range(E) if first_val[e] == A]
    N = min(max(leaf(*state(g, [(a, va), (b, vb)])) for va in range(g + 1) for vb in range(g + 1))
            for a, b in itertools.combinations(range(E), 2))
    shape = {}
    for e1 in firsts:
        br = branch[e1]
        sw = [v for v in range(1, g + 1) if br[v] != br[v - 1]]
        shape[str(EDGES[e1])] = dict(switches_at=[str(Fr(v, g)) for v in sw], n_switches=len(sw),
                                     segments=[[str(Fr(v, g)), [str(EDGES[k]) for k in br[v]]] for v in [0] + sw])
    return dict(g=g, A=str(Fr(A, g)), N=str(Fr(N, g)), A_f=A / g, N_f=N / g, ratio=A / N if N else None,
                first_probes=[str(EDGES[e]) for e in firsts], shape=shape)


def check(trials=150, seed=1):
    g = 2; rng = random.Random(seed); bad = 0
    for _ in range(trials):
        e1, e2 = rng.sample(range(len(EDGES)), 2); v1, v2 = rng.randrange(g + 1), rng.randrange(g + 1)
        free = [e for e in range(len(EDGES)) if e not in (e1, e2)]
        W = np.array(list(itertools.product(range(g + 1), repeat=len(free))), dtype=np.int64)
        full = np.zeros((len(W), len(EDGES)), dtype=np.int64); full[:, free] = W; full[:, e1] = v1; full[:, e2] = v2
        lens = full @ P.T                                    # (w, paths)
        brute = int((lens - lens.min(axis=1, keepdims=True)).max(axis=0).min())
        bad += brute != leaf(*state(g, [(e1, v1), (e2, v2)]))
    # negative control: a wrong formula (swap lo and hi) must disagree somewhere
    lo, hi = state(g, [(0, 1), (5, 0)]); wrong = int(((P * lo) @ Q.T - (Q * hi) @ P.T).max(axis=1).min())
    return dict(trials=trials, mismatches=bad, negative_control_differs=wrong != leaf(lo, hi))


if __name__ == '__main__':
    if sys.argv[1] == 'check':
        print(json.dumps(check()))
    else:
        t = time.time(); r = run(int(sys.argv[1])); r['secs'] = round(time.time() - t, 1); print(json.dumps(r), flush=True)
