"""One family, two different first-answer deadlines; reuse the minimax in check.py."""
from check import solve, worlds
from itertools import product
import sys


def reverse(rows):
    return [(v,g,f) for v,f,g in rows]


def example(a,b,c,ef,eg):
    if c == a:
        return reverse(worlds(b,a,c,eg))
    if c == b:
        return list(worlds(a,b,c,ef))
    k,h,p,q = a+b-c, c-b, ef-c, eg-c
    assert 0 <= p <= k and 0 <= q <= k and min(c-a,h) > 0
    rows = []
    for bits in product((0,1), repeat=c):
        X, U, V = bits[:k],bits[k:k+h],bits[k+h:]
        D = tuple(x & V[0] for x in X[:p])
        R = tuple(x & U[0] for x in X[:q])
        Y, Z = D + X[p:], R + X[q:]
        f = (sum(U)==1) != (sum(Y)==1)
        g = (sum(V)==1) != (sum(Z)==1)
        rows.append((bits+D+R, f,g))
    return rows


def costs(rows):
    a,b,c,e = solve(rows)
    rb,ra,rc,g = solve(reverse(rows))
    assert (a,b,c) == (ra,rb,rc)
    return a,b,c,e,g


def test(t):
    actual = costs(example(*t))
    assert t == actual, (t,actual)


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Assertions required.")
    same = [(x,any(x),any(x)) for x in product((0,1), repeat=3)]
    assert costs(same) == (3,3,3,3,3)
    trial = example(2,2,3,4,3)
    print("order control",costs(trial),costs(reverse(trial)))
    assert costs(trial) == (2,2,3,4,3) and costs(reverse(trial)) == (2,2,3,3,4)
    if sys.argv[1:] == ["small"]:
        test((2,2,3,4,4))
        print("Both costly, 2 2 3 4 4")
    else:
        total=0
        for a,b in product(range(1,4),repeat=2):
            trials=0
            for c in range(max(a,b),a+b+1):
                for ef in range(c,(c if c==a else a+b)+1):
                    for eg in range(c,(c if c==b else a+b)+1):
                        test((a,b,c,ef,eg))
                        trials+=1
            total+=trials
            print("A B combinations",a,b,trials)
        print("Total checked",total)
