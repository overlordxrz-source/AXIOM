"""Exact decision costs in fair-world totals. No floating point."""
from functools import cache
from math import comb
import json
import resource


def trees(n, start=0):
    if n == 1:
        yield start
    for k in range(1, n):
        for a in trees(k, start):
            for b in trees(n-k, start+k):
                for op in '&|':
                    yield op, a, b


def network(t):
    edges = []
    new = iter(range(2, 100))

    def add(t, s, z):
        if isinstance(t, int):
            edges.append((s, z, t))
        else:
            op, a, b = t
            if op == '&':
                m = next(new)
                add(a, s, m)
                add(b, m, z)
            else:
                add(a, s, z)
                add(b, s, z)
    add(t, 0, 1)
    return edges


def connected(edges, bits):
    reached = {0}
    while True:
        old = len(reached)
        for u, v, i in edges:
            if bits >> i & 1 and (u in reached or v in reached):
                reached.update((u, v))
        if len(reached) == old:
            return 1 in reached


def formula(t, masks):
    if isinstance(t, int):
        return masks[t], 2, 1, 2, True
    op, a, b = t
    x, m, u, c, l = formula(a, masks)
    y, n, v, d, r = formula(b, masks)
    alt = l and r and all(isinstance(k, int) or k[0] != op for k in (a, b))
    if op == '&':
        return x & y, m*n, u*v, min(c*n+u*d, d*m+v*c), alt
    return x | y, m*n, m*n-(m-u)*(n-v), min(c*n+(m-u)*d, d*m+(n-v)*c), alt


def optimum(target, masks, full):
    @cache
    def solve(s):
        if not s & target or not s & ~target:
            return 0, ()
        options = {}
        for i, mask in enumerate(masks):
            a, b = s & mask, s & ~mask
            if a and b:
                options[i] = s.bit_count()+solve(a)[0]+solve(b)[0]
        best = min(options.values())
        return best, tuple(i for i in options if options[i] == best)
    out = solve(full)
    solve.cache_clear()
    return out


def scan(n):
    worlds = range(2**n)
    full = (1 << len(worlds))-1
    masks = [sum(1 << w for w in worlds if w >> i & 1) for i in range(n)]
    result = dict(n=n, trees=0, gaps=0, alternating=0, alt_gaps=0)
    for t in trees(n):
        edges = network(t)
        graph = sum(1 << w for w in worlds if connected(edges, w))
        target, denom, yes, depth, alt = formula(t, masks)
        if graph != target or yes != target.bit_count() or denom != len(worlds):
            raise ValueError(t)
        best, actions = optimum(target, masks, full)
        if best > depth:
            raise ValueError('negative gap')
        result['trees'] += 1
        result['alternating'] += alt
        if depth > best:
            result['gaps'] += 1
            result['alt_gaps'] += alt
            witness = dict(tree=t, total=best, depth=depth, denom=denom, roots=actions)
            result.setdefault('first', witness)
            if alt:
                result.setdefault('first_alt', witness)
    if result['trees'] != comb(2*n-2, n-1)//n * 2**(n-1):
        raise ValueError('cardinality')
    return result


if __name__ == '__main__':
    if optimum(8, [10, 12], 15) != (6, (0, 1)):
        raise ValueError('AND control')
    if connected(network(('&',0,1)), 1) == connected(network(('|',0,1)), 1):
        raise ValueError('mutation')
    for n in range(1,7):
        print(json.dumps(scan(n)), flush=True)
        if resource.getrusage(resource.RUSAGE_SELF).ru_maxrss > 512*1024**2:
            raise MemoryError('macOS RSS')
