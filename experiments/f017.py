"""F017: shared features of all optimal decision trees and their margins. python -m experiments.f017 OUT"""
import json, random, sys
from fractions import Fraction as Q
from functools import lru_cache

def instance(rng, n=6, m=5):
    while True:
        f = [rng.randint(0, 1) for _ in range(n)]
        if 0 < sum(f) < n: break
    while True:
        T = [[rng.randint(0, 1) for _ in range(n)] for _ in range(m)]
        if all(any(t[a] != t[b] for t in T) for a in range(n) for b in range(n) if f[a] != f[b]): break
    return f, T, [rng.randint(1, 3) for _ in range(m)]

def solver(f, T, price, banned=frozenset()):
    """W(S) = |S| * expected cost from promise S (exact). Returns W and A*."""
    n = len(f); masks = [sum(1 << w for w in range(n) if t[w]) for t in T]
    @lru_cache(None)
    def W(S):
        if len({f[w] for w in range(n) if S >> w & 1}) <= 1: return Q(0)
        best = None
        for i, mk in enumerate(masks):
            if i in banned: continue
            a, b = S & mk, S & ~mk
            if a and b:
                wa, wb = W(a), W(b)
                if wa is None or wb is None: continue
                v = bin(S).count('1')*price[i]+wa+wb
                if best is None or v < best: best = v
        return best if best is not None else None
    def A(S):
        return [i for i, mk in enumerate(masks) if i not in banned and S & mk and S & ~mk and W(S & mk) is not None and W(S & ~mk) is not None and bin(S).count('1')*price[i]+W(S & mk)+W(S & ~mk) == W(S)]
    return W, A, masks

def used_by_all_and_some(f, T, price):
    """core: tests in every optimal tree; some: in at least one. By the margin fact, core = tests whose ban raises the value."""
    n = len(f); full = (1 << n)-1; W, A, masks = solver(f, T, price); v = W(full); core, some = [], set()
    for t in range(len(T)):
        Wb, _, _ = solver(f, T, price, frozenset([t]))
        if Wb(full) is None: core.append((t, None))              # no tree without t separates: necessary, infinite margin
        elif Wb(full) > v: core.append((t, (Wb(full)-v)/n))      # margin in expected-cost units
    def walk(S):                                              # every test that some optimal tree uses at a reachable node
        for i in A(S):
            some.add(i); [walk(x) for x in (S & masks[i], S & ~masks[i]) if len({f[w] for w in range(n) if x >> w & 1}) > 1]
    if len({*f}) > 1: walk(full)
    def count(S):
        if len({f[w] for w in range(n) if S >> w & 1}) <= 1: return 1
        return sum(count(S & masks[i])*count(S & ~masks[i]) for i in A(S))
    return v/n, dict(core), some, count(full), A, masks

def one_tree(f, A, masks, rng):
    n = len(f); used = set(); choice = {}
    def walk(S):
        if len({f[w] for w in range(n) if S >> w & 1}) <= 1: return
        i = rng.choice(A(S)); choice[S] = i; used.add(i); walk(S & masks[i]); walk(S & ~masks[i])
    walk((1 << n)-1); return choice, used

def tree_cost(f, masks, price, choice):
    n = len(f)
    def c(S):
        if len({f[w] for w in range(n) if S >> w & 1}) <= 1: return Q(0)
        i = choice[S]; return bin(S).count('1')*price[i]+c(S & masks[i])+c(S & ~masks[i])
    return c((1 << n)-1)/n

if __name__ == '__main__':
    rng = random.Random(17017); R = dict(instances=0, nonunique=0, core_empty=0, core_tests=0, cert=0, cert_violated=0, core_stay=0, core_trials=0, cert_and_stay=0, tree_stay=0, tree_trials=0, tree_tests_stay=0, tree_tests_trials=0)
    margins = []
    for k in range(2000):
        f, T, p = instance(rng); n = len(f); v, core, some, cnt, A, masks = used_by_all_and_some(f, T, p)
        R['instances'] += 1; R['nonunique'] += cnt > 1; R['core_empty'] += not core; R['core_tests'] += len(core); R['necessary_tests'] = R.get('necessary_tests', 0)+sum(m is None for m in core.values()); R['cost_core_empty'] = R.get('cost_core_empty', 0)+(not any(m is not None for m in core.values())); margins += [float(m) for m in core.values() if m is not None]
        choice, used = one_tree(f, A, masks, rng)
        for _ in range(5):
            d = [Q(rng.randint(-50, 50), 100) for _ in p]; p2 = [a+b for a, b in zip(p, d)]; delta = max(abs(x) for x in d)
            v2, core2, some2, cnt2, A2, m2 = used_by_all_and_some(f, T, p2)
            for t, mg in core.items():
                if mg is None: continue                               # necessary tests stay core trivially; scored only for cost-core tests
                c = mg > 2*delta*(n-1); stay = t in core2; R['core_trials'] += 1; R['core_stay'] += stay; R['cert'] += c; R['cert_and_stay'] += c and stay; R['cert_violated'] += c and not stay
            R['tree_trials'] += 1; R['tree_stay'] += tree_cost(f, masks, p2, choice) == v2
            R['tree_tests_trials'] += 1; R['tree_tests_stay'] += used <= some2
    R['margin_quartiles'] = sorted(margins)[len(margins)//4::len(margins)//4][:3] if margins else []
    json.dump(R, open(sys.argv[1], 'x'), indent=1); print(json.dumps(R, indent=1))
