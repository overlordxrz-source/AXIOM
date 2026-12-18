"""F019 rev 2: which tied optimum survives a small price change, in two domains?

Run: .venv/bin/python -m experiments.f019 OUT.json [--smoke]
Exact rationals throughout. D1 = F015 test trees (n = 6 worlds, m = 5 tests, integer prices 1..W).
D2 = monotone lattice paths on a k x k grid (integer edge weights 1..W).
A member of the optimal set is a set of components: (promise, test) pairs for a tree, edges for a path.
Selectors among tied optima (|Opt| >= 2): central = largest mean Jaccard overlap with the other optima,
peripheral = smallest; uniform = the exact average over Opt. A selector 'survives' a perturbation if its
member is still optimal under the perturbed prices (exact comparison with the perturbed optimum).
"""
import json, random, sys
from fractions import Fraction as Q
from itertools import combinations
from math import comb

from experiments.f017 import solver

CAP = 400  # instances with more optimal members than this are skipped and counted


def d1_instance(rng, W, n=6, m=5):
    while True:
        f = [rng.randint(0, 1) for _ in range(n)]
        if 0 < sum(f) < n:
            break
    while True:
        T = [[rng.randint(0, 1) for _ in range(n)] for _ in range(m)]
        if all(any(t[a] != t[b] for t in T) for a in range(n) for b in range(n) if f[a] != f[b]):
            break
    return f, T, [rng.randint(1, W) for _ in range(m)]


def d1_members(f, T, price):
    n = len(f)
    Wf, A, masks = solver(f, T, price)
    pure = lambda S: len({f[w] for w in range(n) if S >> w & 1}) <= 1
    memo = {}

    def trees(S):
        if pure(S):
            return [frozenset()]
        if S in memo:
            return memo[S]
        out = []
        for i in A(S):
            for l in trees(S & masks[i]):
                for r in trees(S & ~masks[i]):
                    out.append(l | r | {(S, i)})
                    if len(out) > CAP:
                        memo[S] = out
                        return out
        memo[S] = out
        return out

    full = (1 << n) - 1
    return trees(full), Wf(full) / n


def d1_cost(member, price, n=6):
    return sum(bin(S).count('1') * price[i] for S, i in member) / Q(n)


def d1_value(f, T, price):
    Wf, _, _ = solver(f, T, price)
    return Wf((1 << len(f)) - 1) / len(f)


def d2_paths(k):
    """All monotone paths from (0,0) to (k-1,k-1) as frozensets of edge ids."""
    eid = {}
    for r in range(k):
        for c in range(k):
            if c + 1 < k:
                eid[(r, c, 'R')] = len(eid)
            if r + 1 < k:
                eid[(r, c, 'D')] = len(eid)
    paths = []
    for downs in combinations(range(2 * k - 2), k - 1):
        r = c = 0
        es = []
        for step in range(2 * k - 2):
            if step in downs:
                es.append(eid[(r, c, 'D')]); r += 1
            else:
                es.append(eid[(r, c, 'R')]); c += 1
        paths.append(frozenset(es))
    assert len(paths) == comb(2 * k - 2, k - 1)
    return paths, len(eid)


def jaccard(a, b):
    u = len(a | b)
    return Q(len(a & b), u) if u else Q(1)


def selectors(opt, rng):
    cen = []
    for x in opt:
        cen.append(sum(jaccard(x, y) for y in opt if y is not x) / (len(opt) - 1))
    hi, lo = max(cen), min(cen)
    central = rng.choice([x for x, c in zip(opt, cen) if c == hi])
    peripheral = rng.choice([x for x, c in zip(opt, cen) if c == lo])
    return central, peripheral, hi == lo, rng.choice(opt)


def perturb(rng, p, delta):
    # independent per component, uniform on a 1001-point grid in [-delta, delta]
    return [a + Q(rng.randint(-500, 500), 500) * delta for a in p]


def new_acc():
    return dict(instances=0, tied=0, skipped_cap=0, flat=0, trials=0, central=0, peripheral=0,
                uniform=Q(0), random=0, some=0, outsider=0, residual_tie=0, diffs_cp=[], diffs_cu=[])


def record(acc, opt, cost2, v2, central, peripheral, rnd):
    surv = [cost2(x) == v2 for x in opt]
    acc['trials'] += 1
    sc = cost2(central) == v2
    sp = cost2(peripheral) == v2
    su = Q(sum(surv), len(opt))
    acc['central'] += sc; acc['peripheral'] += sp; acc['uniform'] += su
    acc['random'] += cost2(rnd) == v2
    acc['some'] += any(surv); acc['outsider'] += not any(surv); acc['residual_tie'] += sum(surv) >= 2
    # identity check: tree-level gap = P(some stays) - E[uniform member stays]
    return int(sc) - int(sp), Q(int(sc)) - su


def summarise(acc):
    t = acc['trials']
    out = {k: v for k, v in acc.items() if k not in ('diffs_cp', 'diffs_cu', 'uniform')}
    if t:
        out['rate_central'] = acc['central'] / t
        out['rate_peripheral'] = acc['peripheral'] / t
        out['rate_uniform'] = float(acc['uniform'] / t)
        out['rate_some'] = acc['some'] / t
        out['rate_random'] = acc['random'] / t
        out['rate_outsider'] = acc['outsider'] / t
        for key in ('diffs_cp', 'diffs_cu'):
            d = [float(x) for x in acc[key]]  # one entry per tied instance (mean over its perturbations)
            mu = sum(d) / len(d)
            sd = (sum((x - mu) ** 2 for x in d) / (len(d) - 1)) ** .5 if len(d) > 1 else float('nan')
            out[key.replace('diffs', 'mean')] = mu
            out[key.replace('diffs', 'se')] = sd / len(d) ** .5 if len(d) > 1 else float('nan')
    return out


def run(smoke=False):
    res = {}
    n_inst = 10 if smoke else 300
    reps = 5
    deltas = [Q(1, 10), Q(1, 2)]
    # ---- D1: test trees
    for W in (2, 3, 5):
        rng = random.Random((9919 if smoke else 19019) * 100 + W)
        accs = {d: new_acc() for d in deltas}
        for _ in range(n_inst):
            f, T, p = d1_instance(rng, W)
            opt, v = d1_members(f, T, p)
            for d in deltas:
                accs[d]['instances'] += 1
            if len(opt) > CAP:
                for d in deltas:
                    accs[d]['skipped_cap'] += 1
                continue
            assert all(d1_cost(x, p) == v for x in opt)
            if len(opt) < 2:
                continue
            central, peripheral, flat, rnd = selectors(opt, rng)
            for d in deltas:
                acc = accs[d]; acc['tied'] += 1; acc['flat'] += flat
                cp, cu = [], []
                for _ in range(reps):
                    p2 = perturb(rng, p, d)
                    v2 = d1_value(f, T, p2)
                    a, b = record(acc, opt, lambda x: d1_cost(x, p2), v2, central, peripheral, rnd)
                    cp.append(a); cu.append(b)
                acc['diffs_cp'].append(Q(sum(cp), reps)); acc['diffs_cu'].append(sum(cu) / reps)
        for d in deltas:
            res[f'D1_W{W}_delta{d}'] = summarise(accs[d])
    # ---- D2: lattice paths
    for k in (5, 6):
        paths, ne = d2_paths(k)
        for W in (2, 3, 5, 9):
            rng = random.Random((9920 if smoke else 19020) * 100 + 10 * k + W)
            accs = {d: new_acc() for d in deltas}
            for _ in range(n_inst):
                p = [rng.randint(1, W) for _ in range(ne)]
                costs = [sum(p[e] for e in x) for x in paths]
                v = min(costs)
                opt = [x for x, c in zip(paths, costs) if c == v]
                for d in deltas:
                    accs[d]['instances'] += 1
                if len(opt) < 2:
                    continue
                central, peripheral, flat, rnd = selectors(opt, rng)
                for d in deltas:
                    acc = accs[d]; acc['tied'] += 1; acc['flat'] += flat
                    cp, cu = [], []
                    for _ in range(reps):
                        p2 = perturb(rng, p, d)
                        cost2 = lambda x: sum(p2[e] for e in x)
                        v2 = min(cost2(x) for x in paths)
                        a, b = record(acc, opt, cost2, v2, central, peripheral, rnd)
                        cp.append(a); cu.append(b)
                    acc['diffs_cp'].append(Q(sum(cp), reps)); acc['diffs_cu'].append(sum(cu) / reps)
            for d in deltas:
                res[f'D2_k{k}_W{W}_delta{d}'] = summarise(accs[d])
    return res


if __name__ == '__main__':
    smoke = '--smoke' in sys.argv
    out = run(smoke)
    txt = json.dumps(out, indent=1, default=lambda o: float(o) if isinstance(o, Q) else str(o))
    with open(sys.argv[1], 'x') as fh:
        fh.write(txt)
    print(txt)
