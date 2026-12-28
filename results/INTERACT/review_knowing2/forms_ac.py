def antichains(m):
    out = {frozenset()}
    for s in range(1, 1 << m): out |= {A | {s} for A in out if all(s & t != s and s & t != t for t in A)}
    return [sorted(A) for A in out if A]
