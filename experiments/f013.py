"""Test whether isolated transformation shadows determine shared proof cost."""
from itertools import product, permutations
from collections import Counter
from pathlib import Path
import hashlib, json


V = range(1, 8)


def apply(columns, x):
    a, b, c = columns
    return (a if x & 1 else 0) ^ (b if x & 2 else 0) ^ (c if x & 4 else 0)


def dot(x, y):
    return (x & y).bit_count() % 2


def group():
    for cols in product(V, repeat=3):
        p = tuple(apply(cols, x) for x in V)
        if sorted(p) != list(V):
            continue
        # d(g)f evaluated on g(x) equals f(x).
        d = tuple(next(t for t in V if all(dot(t, y) == dot(f, x)
                       for x,y in zip(V,p))) for f in V)
        assert sorted(d) == list(V)
        yield cols, p, d


def equivariant(source, target):
    return sum(all(all(phi[px-1] == q[phi[x-1]-1] for x,px in zip(V,p))
                   for p,q in zip(source,target)) for phi in permutations(V))


def fixed(p):
    return {x for x,y in zip(V,p) if x == y}


def cost(a,b):
    if a & b:
        return 1
    return 2 + int(not a) + int(not b)


def main():
    cols,p,d = zip(*group())
    assert len(cols) == 168
    points,lines = list(map(fixed,p)),list(map(fixed,d))
    assert list(map(len,points)) == list(map(len,lines))
    counts, examples = Counter(), {}
    for i,j in product(range(len(cols)), repeat=2):
        a,b = cost(points[i],points[j]),cost(lines[i],lines[j])
        assert a == cost(points[j],points[i]) and (i != j or a == b)
        counts[f'{a},{b}'] += 1
        if a != b:
            assert {a,b} == {1,2} and all(s[k] for s in (points,lines) for k in (i,j))
            examples.setdefault(f'{a},{b}', [dict(columns=cols[k], points=sorted(points[k]),
                                                 lines=sorted(lines[k])) for k in (i,j)])
    maps = [equivariant(p,t) for t in (p,d)]
    print(json.dumps(dict(counts=counts,examples=examples,maps=maps,total=sum(counts.values()),
          signature=hashlib.sha256(Path('research/stamps/AX14/digicert.tsr').read_bytes()).hexdigest()),indent=2))


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('assertions required')
    main()
