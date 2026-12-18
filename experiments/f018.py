"""F018: which maps between problems carry the optimal-choice relation (n = 4, exhaustive, exact rationals).
Protocol: research/preregistrations/F018.md. python -m experiments.f018 OUT [--smoke]

Problem: worlds 0..3 with weights (uniform, or class sizes for a quotient), truth f, tests = bipartitions (bitmasks,
up to complement), prices. V*(S) = 0 if f constant on S, else min over tests splitting S of
price + sum_side w(side)/w(S) V*(side). A*(S) = set of partitions of S induced by minimising tests.
"""
import itertools, json, random, sys
from fractions import Fraction as Q
from functools import lru_cache

N = 4; FULL = (1 << N) - 1
TESTS = [m for m in range(1, FULL) if m < (FULL ^ m)]
FS = [f for f in itertools.product((0, 1), repeat=N) if 0 < sum(f) < N and f[0] == 0]


def solver(f, fam, price, weight):
    """fam: tuple of test masks over the problem's worlds; weight: tuple per world; returns V, Astar functions."""
    def wt(S): return sum(weight[i] for i in range(len(weight)) if S >> i & 1)
    def const(S): return len({f[i] for i in range(len(f)) if S >> i & 1}) <= 1

    @lru_cache(None)
    def V(S):
        if const(S): return Q(0)
        best = None
        for t in fam:
            a, b = S & t, S & ~t
            if a and b:
                va, vb = V(a), V(b)
                if va is None or vb is None: continue
                c = price[t] + (wt(a) * va + wt(b) * vb) / wt(S)
                best = c if best is None or c < best else best
        return best  # None = unsolvable

    def Astar(S):
        v = V(S); out = set()
        for t in fam:
            a, b = S & t, S & ~t
            if a and b and V(a) is not None and V(b) is not None and price[t] + (wt(a) * V(a) + wt(b) * V(b)) / wt(S) == v:
                out.add(frozenset((a, b)))
        return frozenset(out)

    @lru_cache(None)
    def reach(S):  # promises reachable by some optimal tree from S (non-constant only)
        if const(S): return frozenset()
        r = {S}
        for p in Astar(S):
            for side in p: r |= reach(side)
        return frozenset(r)

    @lru_cache(None)
    def nsplit(S, classes):  # min number of class-splitting test nodes over optimal trees from S
        if const(S): return 0
        best = None
        for t in fam:
            a, b = S & t, S & ~t
            if a and b and frozenset((a, b)) in Astar(S):
                sp = int(any((t & c) not in (0, c) for c in classes))
                v = sp + nsplit(a, classes) + nsplit(b, classes)
                best = v if best is None or v < best else best
        return best
    return V, Astar, reach, nsplit


def solvable(f, fam):
    return all(any((t >> a & 1) != (t >> b & 1) for t in fam) for a, b in itertools.combinations(range(N), 2) if f[a] != f[b])


def partitions(items):
    if not items: yield []; return
    first, rest = items[0], items[1:]
    for p in partitions(rest):
        yield [[first]] + p
        for i in range(len(p)): yield p[:i] + [[first] + p[i]] + p[i + 1:]


def problems(smoke):
    for f in FS:
        for k in range(1, len(TESTS) + 1):
            for fam in itertools.combinations(TESTS, k):
                if not solvable(f, fam): continue
                for pr in itertools.product((1, 2, 3), repeat=k):
                    yield f, fam, dict(zip(fam, map(Q, pr)))
                    if smoke: break
            if smoke and k >= 3: break


def quotient(f, fam, price, classes):
    """Q: one world per class (weight = size); keep tests that are unions of classes, re-expressed on class indices."""
    qf = tuple(f[c[0]] for c in classes); qfam, qprice = [], {}
    for t in fam:
        if all((t >> c[0] & 1) == (t >> w & 1) for c in classes for w in c):
            m = sum(1 << i for i, c in enumerate(classes) if t >> c[0] & 1)
            if m not in qprice or price[t] < qprice[m]: qprice[m] = price[t]
            if m not in qfam: qfam.append(m)
    return qf, tuple(qfam), qprice, tuple(len(c) for c in classes)


def main(out, smoke):
    rng = random.Random(18)
    W1 = (1,) * N; perms = list(itertools.permutations(range(N)))
    c = dict(problems=0, relabel_ok=0, module_checks=0, module_ok=0, neg_pairs=0, neg_equal=0,
             sq_root_same=0, quot_pairs=0, quot_lift=0, quot_fail_one_split=0, quot_fail=0,
             ext_pairs=0, ext_unchanged=0)
    for f, fam, price in problems(smoke):
        c['problems'] += 1
        V, A, reach, nsplit = solver(f, fam, price, W1); root = A(FULL)
        # control 1: relabel worlds (random permutation) -> A* corresponds exactly
        p = rng.choice(perms); mp = lambda m: sum(1 << p[i] for i in range(N) if m >> i & 1)
        f2 = tuple(f[p.index(i)] for i in range(N)); fam2 = tuple(mp(t) for t in fam); pr2 = {mp(t): price[t] for t in fam}
        V2, A2, _, _ = solver(f2, fam2, pr2, W1)
        c['relabel_ok'] += A2(FULL) == frozenset(frozenset(mp(s) for s in part) for part in root) and V2(FULL) == V(FULL)
        # control 2: module = restriction to a subset M; A* on promises inside M agree
        for r in (2, 3):
            for M in itertools.combinations(range(N), r):
                Mm = sum(1 << i for i in M); Vr, Ar, _, _ = solver(f, fam, price, tuple(1 if i in M else 0 for i in range(N)))
                for S in range(1, FULL + 1):
                    if S & ~Mm or V(S) is None: continue
                    c['module_checks'] += 1; c['module_ok'] += Ar(S) == A(S) and Vr(S) == V(S)
        # negative control: same f and family, prices redrawn independently
        pr3 = {t: Q(rng.choice((1, 2, 3))) for t in fam}; _, A3, _, _ = solver(f, fam, pr3, W1)
        c['neg_pairs'] += 1; c['neg_equal'] += A3(FULL) == root
        # class 3: monotone price transform p -> p^2
        _, Asq, _, _ = solver(f, fam, {t: price[t] ** 2 for t in fam}, W1); c['sq_root_same'] += Asq(FULL) == root
        # class 4: quotients
        for part in partitions(list(range(N))):
            if not any(len(x) > 1 for x in part) or any(len({f[w] for w in x}) > 1 for x in part): continue
            qf, qfam, qprice, qw = quotient(f, fam, price, part)
            if len(qfam) == len(set(fam)) and all(qprice.get(m) for m in qfam) and len(qfam) == len(fam): continue  # P has no extra test
            Vq, _, _, _ = solver(qf, qfam, qprice, qw); vq = Vq((1 << len(part)) - 1)
            if vq is None: continue
            c['quot_pairs'] += 1
            if vq == V(FULL): c['quot_lift'] += 1
            else:
                c['quot_fail'] += 1; cls = tuple(sum(1 << w for w in x) for x in part)
                c['quot_fail_one_split'] += nsplit(FULL, cls) == 1
        # class 5: extension by one test of P (Q = P minus t, still solvable)
        for t in fam:
            rest = tuple(x for x in fam if x != t)
            if not rest or not solvable(f, rest): continue
            Vq, _, _, _ = solver(f, rest, {x: price[x] for x in rest}, W1)
            c['ext_pairs'] += 1; c['ext_unchanged'] += Vq(FULL) == V(FULL)
    print(json.dumps(c), file=out, flush=True)
    return c


if __name__ == '__main__':
    smoke = '--smoke' in sys.argv
    print(main(open(sys.argv[1], 'x'), smoke))
