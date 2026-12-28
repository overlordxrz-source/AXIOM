"""Small exact checks for discovery-price.md, no third-party packages."""
from functools import lru_cache
from itertools import product, permutations
from fractions import Fraction as Q
import sys


def finite(n,t,flag,unit,full):
    # Enumerate *all* legal worlds, including ones receiving no cost weight.
    cols = [0]*(n+3*t)
    targets = [0]*(2*t)
    absent = plain = single = total = 0
    for w in product((0,1), repeat=n):
        for x in product((0,1), repeat=3*t):
            triplets = list(zip(x[::3],x[1::3],x[2::3]))
            if any(w) and any((b & c) != d for b,c,d in triplets):
                continue
            mask = 1 << total
            total += 1
            if not any(w):
                absent |= mask
                if not any(x): plain |= mask
            if sum(w) == 1 and not any(x): single |= mask
            for j,bit in enumerate(w+x):
                if bit: cols[j] |= mask
            for j,(b,c,d) in enumerate(triplets):
                if d: targets[2*j] |= mask
                if b or c: targets[2*j+1] |= mask
    assert total == 8**t+(2**n-1)*4**t and single.bit_count()==n and plain.bit_count()==1
    universe = (1 << total)-1
    costs = [flag]*n + [unit]*(3*t)
    def splits(s):
        for j,c in enumerate(cols):
            y = s & c
            if y and y != s:
                yield costs[j], y, s-y
    def settled(s):
        return all(s & c in (0,s) for c in targets)

    # All nondominated (absent worst, linked worst) for deterministic trees.
    @lru_cache(None)
    def frontier(s):
        if settled(s): return ((0,0),)
        seen0, seen1 = bool(s & absent), bool(s & ~absent)
        choices = set()
        for cost,L,R in splits(s):
            for l,r in product(frontier(L),frontier(R)):
                choices.add((seen0*cost+max(l[0],r[0]),seen1*cost+max(l[1],r[1])))
        return tuple(sorted(a for a in choices if not any(
            b != a and b[0]<=a[0] and b[1]<=a[1] for b in choices)))
    base = 3*t*unit
    if full:
        want = [(base,base)]
        if flag*n < t*unit:
            want.append((base+n*flag,2*t*unit+n*flag))
        actual = frontier(universe)
        assert tuple(want)==actual, (n,t,flag,unit,actual)
        frontier.cache_clear()

    # Each objective weighs the absent zero triple sequence and each possible
    # single flag on the same data. The tie objective checks the budget slope.
    weights = [(1,0),(0,1),(1,1),(max(0,2*t*unit-(n+1)*flag),2*flag)]
    @lru_cache(None)
    def weighted(s):
        if not s & (plain|single) or settled(s): return (0,)*len(weights)
        count = [a*bool(s&plain)+b*(s&single).bit_count() for a,b in weights]
        options = [(cost, weighted(L), weighted(R)) for cost,L,R in splits(s)]
        return tuple(min(cost*w+left[j]+right[j] for cost,left,right in options)
                     for j,w in enumerate(count))
    expect = tuple(min((a+n*b)*base,
                       a*(base+n*flag)+b*(2*n*t*unit+n*(n+1)*flag//2)) for a,b in weights)
    got = weighted(universe)
    assert got==expect, (n,t,flag,unit,got,expect)
    weighted.cache_clear()
    return total


def orders(n,t,price):
    # Expected cost of inspecting up to k flags in uniform order on each w.
    perms = list(permutations(range(n)))
    for k in range(n+1):
        costs = []
        for flags in product((0,1), repeat=n):
            bills = []
            for order in perms:
                hit = next((i+1 for i,j in enumerate(order[:k]) if flags[j]), None)
                bills.append((3*t+k*price) if hit is None else (2*t+hit*price))
            costs.append(sum(bills)/len(perms))
        worst = max(costs[1:])
        assert costs[0] == 3*t + k*price
        gain = 3*t - worst
        assert gain == Q(k,n)*(t-price*(2*n-k+1)/2)
        assert gain <= Q(k,n)*(t-price*(n+1)/2)
        if (n,t,price)==(3,3,Q(1)):
            print("Cap", k, "absent overhead",costs[0]-3*t,"linked saving",gain)


if __name__ == "__main__":
    if not __debug__: raise SystemExit("Assertions required")
    assert Q(1,3)*(3-Q(4,2)) == Q(1,3)
    orders(3,3,Q(1))
    # A single early marker saves after one flag, even though N=3.
    assert 1+2*3 < 3*3
    if sys.argv[1:] == ["small"]:
        print("worlds", finite(3,3,1,1,False))
        print("worlds", finite(2,1,1,1,True))
    else:
        cases = list(product(range(1,4),range(1,4),[(1,1),(1,2),(2,1)]))
        for n,t,(flag,unit) in cases:
            finite(n,t,flag,unit,t<=2)
            if (n,t,flag,unit)!=(3,3,1,1): orders(n,t,Q(flag,unit))
        print("Exact deterministic frontiers",sum(t<=2 for n,t,w in cases))
        print("Weighted searches",len(cases),"with four objectives each")
        print("Uniform prefix schedules checked for",len(cases),"parameter triples")
