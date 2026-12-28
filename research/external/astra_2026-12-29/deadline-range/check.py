"""Small exact adaptive searches. Input rows are (available bits, F, G)."""
from functools import lru_cache
from itertools import product
import sys


def solve(rows):
    n = len(rows[0][0])
    all_inputs = (1 << len(rows)) - 1
    def mask(values):
        return sum(1 << i for i,v in enumerate(values) if v)
    bits = tuple(mask(row[0][j] for row in rows) for j in range(n))
    F, G = [mask(row[j] for row in rows) for j in (1,2)]

    def fixed(S, value):
        return (S & value) in (0, S)

    def splits(S):
        for x in bits:
            L = S & x
            if 0 < L < S:
                yield L, S-L

    @lru_cache(None)
    def depth(S, targets):
        if all(fixed(S, v) for v in targets):
            return 0
        return 1+min(max(depth(L, targets), depth(R, targets)) for L,R in splits(S))

    @lru_cache(None)
    def constrained(S, budget):
        if fixed(S, F):
            return depth(S, (G,))
        if budget <= 0:
            return n+1
        return 1+min(max(constrained(L, budget-1), constrained(R, budget-1))
                     for L,R in splits(S))

    A,B,C = (depth(all_inputs, t) for t in ((F,), (G,), (F,G)))
    return A,B,C,constrained(all_inputs, A)


def worlds(a,b,c,e,replace_exact=False):
    if c == a:
        assert b <= a and e == a
        for x in product((0,1), repeat=a):
            yield x, sum(x)==1, any(x[:b])
        return
    k,p = a+b-c, e-c
    assert 0 <= p <= k < b
    for v in product((0,1), repeat=c):
        X,U = v[:b],v[b:]
        D = tuple(x & X[-1] for x in X[:p])
        y = D + X[p:k] + U
        yield v+D, any(y) if replace_exact else sum(y)==1, any(X)


def run(case,verbose=False):
    result = solve(list(worlds(*case)))
    assert case == result, (case, result)
    if verbose:
        print("A B C E", *result)


def controls():
    assert solve(list(worlds(2,3,3,5,replace_exact=True))) == (2,3,3,4)
    assert solve([((x,y,x&y),x&y,x|y) for x,y in product((0,1),repeat=2)]) == (1,2,2,3)
    assert solve([(v,v[0],v[1]) for v in product((0,1),repeat=2)]) == (1,1,2,2)
    print("Controls: OR instead of exactly one lowers E to 4. AND/OR and disjoint cases pass.")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Assertions required.")
    controls()
    if sys.argv[1:] == ["small"]:
        run((2,3,3,5),True)
    else:
        total = 0
        for a,b in product(range(1,4),repeat=2):
            trials = 0
            for c in range(max(a,b),a+b+1):
                for e in range(c,(c if c==a else a+b)+1):
                    run((a,b,c,e), (a,b)==(2,3))
                    trials += 1
            total += trials
            print("A B cases",a,b,trials)
        print("Total tuples checked",total)
