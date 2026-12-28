"""own exact linear algebra over F_p (reviewer's code, written independently of experiments/interact)"""
import itertools
def reduce_rows(rows, p):
    """row echelon basis as dict pivot -> row (fully reduced)"""
    B = {}
    for r in rows:
        r = [x % p for x in r]
        for piv, b in B.items():
            if r[piv]:
                c = r[piv]; r = [(x - c * y) % p for x, y in zip(r, b)]
        piv = next((i for i, x in enumerate(r) if x), None)
        if piv is None: continue
        inv = pow(r[piv], p - 2, p); r = [x * inv % p for x in r]
        for q in list(B):
            if B[q][piv]:
                c = B[q][piv]; B[q] = [(x - c * y) % p for x, y in zip(B[q], r)]
        B[piv] = r
    return B
def rank(rows, p): return len(reduce_rows(rows, p))
def in_span(B, v, p):
    v = [x % p for x in v]
    for piv, b in B.items():
        if v[piv]:
            c = v[piv]; v = [(x - c * y) % p for x, y in zip(v, b)]
    return not any(v)
def price(readings, qs, known, p, cap=None):
    """f(qs | known): fewest readings whose span with known contains all qs; returns (f, list of all cheapest plans as index tuples)"""
    n = len(readings); cap = n if cap is None else cap
    for k in range(cap + 1):
        plans = [S for S in itertools.combinations(range(n), k)
                 if (lambda B: all(in_span(B, q, p) for q in qs))(reduce_rows(list(known) + [readings[i] for i in S], p))]
        if plans: return k, plans
    return None, []
