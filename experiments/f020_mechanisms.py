"""F020: decompose the adaptivity gap of small Boolean query problems into skip types (preregistration F020.md).

Problem: X subset of {0,1}^n, f: X -> {0,1}, budget K. Losses: WC (0 iff exact on X) and BY (uniform error count).
A = best adaptive, N = best fixed set, V_rule = best fixed-priority-list reader with skip rule.
Skip types at history h (consistent set Xh), unread k:
  a  : x_k constant on Xh
  a' : not constant, every fibre of the projection dropping k has size 1
  b  : some fibre has size 2, and f is constant on every size-2 fibre
Losses are kept as integers (WC: 0/1; BY: number of misclassified inputs) for exact comparison.
Usage: python f020_mechanisms.py r1            (exhaustive n=3, K=2)
       python f020_mechanisms.py r2 SEED COUNT (random n=4, K=2 and 3)
       python f020_mechanisms.py controls
"""
import sys, json, random
from itertools import permutations, combinations
from functools import lru_cache

RULES = {'a': {'a'}, 'aa': {'a', 'a2'}, 'b': {'b'}, 'all': {'a', 'a2', 'b'}}


def skip_type(Xh, f, k):
    vals = {x[k] for x in Xh}
    if len(vals) == 1:
        return 'a'
    fib = {}
    for x in Xh:
        fib.setdefault(x[:k] + x[k + 1:], []).append(x)
    big = [v for v in fib.values() if len(v) == 2]
    if not big:
        return 'a2'
    if all(f[v[0]] == f[v[1]] for v in big):
        return 'b'
    return None


def leaf_loss(Xh, f, loss):
    ones = sum(f[x] for x in Xh)
    m = min(ones, len(Xh) - ones)
    return (1 if m else 0) if loss == 'WC' else m


def split(Xh, k):
    c0 = tuple(x for x in Xh if x[k] == 0)
    c1 = tuple(x for x in Xh if x[k] == 1)
    return [c for c in (c0, c1) if c]


def combine(vals, loss):
    return max(vals) if loss == 'WC' else sum(vals)


def make_solvers(n, f, loss):
    @lru_cache(maxsize=None)
    def A(Xh, unread, K):
        best = leaf_loss(Xh, f, loss)
        if K == 0 or best == 0:
            return best
        for k in range(n):
            if unread >> k & 1:
                v = combine([A(c, unread & ~(1 << k), K - 1) for c in split(Xh, k)], loss)
                best = min(best, v)
        return best

    def V(Xh, unread, K, pi, rule):
        if K > 0:
            for k in pi:
                if unread >> k & 1 and skip_type(Xh, f, k) not in rule:
                    return combine([V(c, unread & ~(1 << k), K - 1, pi, rule) for c in split(Xh, k)], loss)
        return leaf_loss(Xh, f, loss)
    return A, V


def analyse(n, X, f, K, loss):
    X = tuple(X)
    full = (1 << n) - 1
    A, V = make_solvers(n, f, loss)
    a = A(X, full, K)
    N = min(combine([leaf_loss(tuple(x for x in X if tuple(x[i] for i in S) == key), f, loss)
                     for key in {tuple(x[i] for i in S) for x in X}], loss) for S in combinations(range(n), K))
    out = {'A': a, 'N': N}
    for name, rule in RULES.items():
        out['V_' + name] = min(V(X, full, K, pi, rule) for pi in permutations(range(n)))
    out['rem'] = min(out['V_a'], out['V_aa'], out['V_b'], out['V_all']) - a
    out['has_b'] = has_b(n, X, f)
    return out


def has_b(n, X, f):
    """Does type b occur at any history (any partial assignment with nonempty consistent set)?"""
    from itertools import product
    for assign in product((0, 1, None), repeat=n):
        Xh = tuple(x for x in X if all(v is None or x[i] == v for i, v in enumerate(assign)))
        if not Xh:
            continue
        for k in range(n):
            if assign[k] is None and skip_type(Xh, f, k) == 'b':
                return True
    return False


def cube(n):
    from itertools import product
    return [tuple(t) for t in product((0, 1), repeat=n)]


def controls():
    C = cube(3)
    mux = {x: (x[1] if x[0] == 0 else x[2]) for x in C}
    par = {x: x[0] ^ x[1] ^ x[2] for x in C}
    rows = []
    for name, f in (('multiplexer', mux), ('parity', par)):
        for loss in ('WC', 'BY'):
            r = analyse(3, C, f, 2, loss); r.update(tag=name, loss=loss, size=len(C)); rows.append(r)
    # negative control for the skip classifier: on the multiplexer at root, no coordinate is skippable;
    # after s=1, y must be type b; after s=0, z must be type b.
    X1 = tuple(x for x in C if x[0] == 1); X0 = tuple(x for x in C if x[0] == 0)
    rows.append({'tag': 'classifier', 'root': [skip_type(tuple(C), mux, k) for k in range(3)],
                 's=1': [skip_type(X1, mux, k) for k in (1, 2)], 's=0': [skip_type(X0, mux, k) for k in (1, 2)]})
    # order class: x1<=x2<=x3 ; after x2=0, x1 is type a
    O = [x for x in C if x[0] <= x[1] <= x[2]]
    rows.append({'tag': 'classifier_order', 'after_x2=0_x1': skip_type(tuple(x for x in O if x[1] == 0), mux, 0)})
    return rows


def r1():
    C = cube(3)
    for mask in range(1, 256):
        X = [C[i] for i in range(8) if mask >> i & 1]
        for fm in range(2 ** len(X)):
            f = {x: (fm >> j) & 1 for j, x in enumerate(X)}
            for loss in ('WC', 'BY'):
                r = analyse(3, X, f, 2, loss); r.update(mask=mask, fm=fm, loss=loss, size=len(X))
                yield r


def r2(seed, count):
    rng = random.Random(seed)
    C = cube(4)
    for i in range(count):
        mask = rng.randrange(1, 1 << 16)
        X = [C[j] for j in range(16) if mask >> j & 1]
        f = {x: rng.randrange(2) for x in X}
        fm = sum(f[x] << j for j, x in enumerate(X))
        for K in (2, 3):
            for loss in ('WC', 'BY'):
                r = analyse(4, X, f, K, loss); r.update(i=i, mask=mask, fm=fm, K=K, loss=loss, size=len(X))
                yield r


if __name__ == '__main__':
    mode = sys.argv[1]
    gen = controls() if mode == 'controls' else r1() if mode == 'r1' else r2(int(sys.argv[2]), int(sys.argv[3]))
    for r in gen:
        print(json.dumps(r), flush=True)
