"""Reviewer's checks of Theorem 24 (own code). Exact rational ranks. Inspection costs computed as exact decision-tree depth
(adaptive minimax over partial assignments) and certificate size, for relations (one optimum: any cheapest plan is right)
and functions (all optima, N, price)."""
import itertools, sys
from functools import lru_cache
from rev23 import rank_q

def cheapest(R, q):
    for k in range(0, len(R) + 1):
        opt = [S for S in itertools.combinations(range(len(R)), k) if rank_q([R[i] for i in S] + [q]) == rank_q([R[i] for i in S] or [[0] * len(q)])]
        if opt: return k, frozenset(opt)
    return None, frozenset()

def costs(Theta, accept, m):
    """Theta: list of instances (tuples in {0,1}^m); accept[theta]: set of right answers. Returns (D, C):
    D = fewest inspections an adaptive solver that is always right needs in the worst case; C = largest over instances of the
    smallest set of inspected values that forces a common right answer (certificate)."""
    Theta = list(Theta)
    def common(rho):
        cons = [t for t in Theta if all(t[k] == v for k, v in rho)]
        s = None
        for t in cons: s = set(accept[t]) if s is None else s & set(accept[t])
        return cons, bool(s)
    @lru_cache(None)
    def D(rho):
        cons, ok = common(rho)
        if ok: return 0
        done = {k for k, _ in rho}; best = 10 ** 9
        for k in range(m):
            if k in done: continue
            vals = {t[k] for t in cons}
            best = min(best, 1 + max(D(tuple(sorted(rho + ((k, v),)))) for v in vals))
        return best
    def C(t):
        for s in range(m + 1):
            for K in itertools.combinations(range(m), s):
                if common(tuple((k, t[k]) for k in K))[1]: return s
    return D(()), max(C(t) for t in Theta)

def family_24d(m):
    e = [(1, 0, 0), (0, 1, 0), (0, 0, 1)]; q = (1, 1, 1); info = {}
    for bs in itertools.product((0, 1), repeat=m):
        price, opt = cheapest(e + [(2, b, 0) for b in bs], q); info[bs] = (price, opt)
    return info

if __name__ == "__main__":
    for m in (5, 6):
        info = family_24d(m); Th = list(info)
        prices = {p for p, _ in info.values()}; base = all((0, 1, 2) in o for _, o in info.values())
        Nz = len(info[(0,) * m][1]); Ns = {len(info[tuple(int(i == k) for i in range(m))][1]) for k in range(m)}
        print("24d m=%d | prices %s | {e1,e2,e3} cheapest in all: %s | distinct sets of optima: %d of %d | N(all 0) = %d, N(one b_k = 1) = %s" %
              (m, prices, base, len({o for _, o in info.values()}), 2 ** m, Nz, sorted(Ns)), flush=True)
        for name, acc in [("one optimum", {t: info[t][1] for t in Th}), ("all optima", {t: {info[t][1]} for t in Th}),
                          ("N", {t: {len(info[t][1])} for t in Th}), ("price", {t: {info[t][0]} for t in Th})]:
            print("     %-12s adaptive inspections D = %d, certificate C = %d" % ((name,) + costs(Th, acc, m)), flush=True)
    # 24(e): finding for sure vs certifying. Readings e1, e2, r_k = (1, b_k), question (1, 1).
    for m in (4, 5, 6):
        Th_all = list(itertools.product((0, 1), repeat=m)); Th_one = [t for t in Th_all if sum(t) == 1]
        acc = {t: cheapest([(1, 0), (0, 1)] + [(1, b) for b in t], (1, 1))[1] for t in Th_all}
        print("24e m=%d | promise 'exactly one b_k = 1': one optimum D = %d, C = %d | no promise: D = %d, C = %d" %
              ((m,) + costs(Th_one, acc, m) + costs(Th_all, acc, m)), flush=True)
    # Astra's two menus: F = (t, 1, 1), t in {1, 3}; question (1, 2, 4)
    R = lambda t: [(1, 0, 0), (0, 1, 0), (0, 0, 1), (1, 1, 0), (0, 1, 1), (t, 1, 1)]
    for t in (1, 3):
        p, o = cheapest(R(t), (1, 2, 4)); print("Astra t=%d: price %d, cheapest plans %d, ABC among them: %s" % (t, p, len(o), (0, 1, 2) in o))
