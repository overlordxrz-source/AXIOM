"""Compute joint purchase costs by exhaustive subset enumeration, not parity solving."""
import hashlib
import json
from pathlib import Path


def supports(n, twists):
    return [[(1 << (2*i+x)) | (1 << (2*((i+1)%n)+(x ^ (i in twists))))
             for x in (0, 1)] for i in range(n)]


def costs(edges):
    n = len(edges)
    best = [2*n+1]*(1 << n)
    for bought in range(1 << (2*n)):
        satisfied = sum(1 << i for i,(a,b) in enumerate(edges)
                        if bought & a == a or bought & b == b)
        best[satisfied] = min(best[satisfied], bought.bit_count())
    # Downward closure over goal subsets.
    for i in range(n):
        for mask in range(1 << n):
            if mask & (1 << i):
                low = mask ^ (1 << i)
                best[low] = min(best[low], best[mask])
    return best


def main():
    stamp = Path('research/stamps/AX12/digicert.tsr')
    rows = []
    for n in range(3,9):
        grids = [supports(n,t) for t in (set(),{0},{0,1})]
        a,b,c = map(costs,grids)
        tree = [[sum(min(x.bit_count() for x in pair)
                     for i,pair in enumerate(grid) if mask >> i & 1)
                 for mask in range(1 << n)] for grid in grids]
        if not (a[:-1] == b[:-1] and a == c and a[-1] == n and b[-1] == n+1
                and all(v == 2*m.bit_count() for arm in tree for m,v in enumerate(arm))):
            raise ValueError((n,a,b,c,tree))
        rows.append(dict(n=n,plain=a,twisted=b,double=c,tree=tree[0]))
    print(json.dumps(dict(stamp=hashlib.sha256(stamp.read_bytes()).hexdigest(),rows=rows)))


if __name__ == '__main__':
    main()
