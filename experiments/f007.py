"""Compare a composed threshold with unconstrained exact first actions."""
import json
from fractions import Fraction as Q
from itertools import combinations
from experiments.ax6 import roots, require


def solve(costs, e=None):
    ps = (Q(1,2),)*len(costs)
    if e is None:
        return roots(ps, costs, lambda *w: any(w))
    return roots(ps+(Q(1,2),), costs+(e,), lambda *w: w[-1] and any(w[:-1]))


def main():
    witnesses = []
    for costs, expected, second in [((1,2,6), Q(27,8), 1), ((1,3,4), Q(7,2), 3)]:
        extended = costs+(Q(5,2),)
        require(solve(costs) == (Q(7,2), [0]), 'standalone')
        require(solve(extended) == (expected,[0]), 'extension')
        require(solve(extended[1:])[1] == [second-1], 'trajectory')
        v, first = solve(extended, Q(55,2))
        witnesses.append(first)
        print(json.dumps(dict(costs=costs, after_failure=second, first=first, value=str(v))))
    require(witnesses == [[0],[4]], 'shared-summary prediction not refuted')
    counts = [0]*3
    for abc in combinations(range(1,7),3):
        for i in range(1,14):
            c = abc+(Q(i,2),)
            threshold = sum(x*2**(3-j) for j,x in enumerate(sorted(c)))
            for j, delta in enumerate((-1,0,1)):
                _, first = solve(c, threshold+Q(delta,4))
                require((4 in first) == (delta <= 0) and (first==[4]) == (delta < 0),
                        (c,delta,first))
                counts[j] += 1
    require(counts == [260]*3, 'grid')
    print(json.dumps(dict(unique=counts[0], tie=counts[1], excluded=counts[2])))


if __name__ == '__main__':
    main()
