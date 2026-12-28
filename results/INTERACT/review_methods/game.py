"""reviewer's exact inspection game over F_p (small p): every weight assignment, up to the scale of each reading, is a world.
A solver inspects readings one at a time (it sees the whole weight vector of the reading); it is done when the inspected readings
contain a set of a readings that answers q (a = the price, constant on the family). Computed exactly over ALL adaptive strategies:
W = optimal worst case over the family, E = optimal average with the worlds of the family equally likely (deterministic solvers;
by Yao, E is also the best worst-case expectation of solvers that draw lots, when the family is closed under the symmetry used)."""
import itertools, functools
from fractions import Fraction
from lin import reduce_rows, in_span
def classes(supp, N, p):
    out = []
    for w in itertools.product(range(1, p), repeat=len(supp) - 1):
        v = [0] * N; v[supp[0]] = 1
        for j, x in zip(supp[1:], w): v[j] = x
        out.append(tuple(v))
    return out
def solve(supps, N, q, a, p, family, want_avg=True):
    cl = [classes(s, N, p) for s in supps]; R = len(supps)
    worlds = [w for w in itertools.product(*[range(len(c)) for c in cl]) if family([cl[i][w[i]] for i in range(R)])]
    n = len(worlds); assert n, "empty family"
    mask = [[0] * len(cl[i]) for i in range(R)]
    for b, w in enumerate(worlds):
        for i in range(R): mask[i][w[i]] |= 1 << b
    full = (1 << n) - 1
    def done(state):
        ins = [i for i in range(R) if state[i] >= 0]
        return any(in_span(reduce_rows([cl[i][state[i]] for i in S], p), q, p) for S in itertools.combinations(ins, a))
    @functools.lru_cache(maxsize=None)
    def go(state, m):
        if done(state): return 0, Fraction(0)
        bestW = None; bestE = None
        for u in range(R):
            if state[u] >= 0: continue
            worst = 0; avg = Fraction(0); tot = bin(m).count("1")
            for v in range(len(cl[u])):
                m2 = m & mask[u][v]
                if not m2: continue
                s2 = state[:u] + (v,) + state[u + 1:]; w2, e2 = go(s2, m2)
                worst = max(worst, 1 + w2); avg += Fraction(bin(m2).count("1"), tot) * (1 + e2)
            bestW = worst if bestW is None else min(bestW, worst); bestE = avg if bestE is None else min(bestE, avg)
        return bestW, bestE
    W, E = go(tuple([-1] * R), full)
    return W, E, n
