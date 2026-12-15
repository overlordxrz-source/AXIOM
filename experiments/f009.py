"""Worst and uniform price discovery regret from execution-world enumeration."""
import json
from fractions import Fraction as Q
from itertools import permutations
from experiments.ax6 import require


def paid(order, cheap):
    cost = 0
    for world in range(1 << len(order)):
        for i in order:
            cost += 1 if i == cheap else 3
            if world >> i & 1:
                break
    return cost


def check(n):
    labels = tuple(range(n))
    orders = list(permutations(labels))
    require(len({paid(o,None) for o in orders}) == 1, 'equal price')
    best = [min(paid(o,j) for o in orders) for j in labels]
    loss = {o: tuple(paid(o,j)-best[j] for j in labels) for o in orders}
    require(all(v[o[0]] == 0 and min(v[i] for i in o[1:]) > 0
                for o,v in loss.items()), 'execution order')
    unit = 4*(1 << n)
    for b in labels:
        # Hit branches cost zero regret. Enumerate even redundant miss-path permutations.
        worst = total = float('inf')
        for tests in permutations(labels, b):
            unknown = set(labels)-set(tests)
            for v in loss.values():
                worst = min(worst, max(v[j] for j in unknown))
                total = min(total, sum(v[j] for j in unknown))
        # Uniformly draw a permutation, inspect its prefix and on a miss run suffix first.
        mixed = [sum(loss[o[b:]+o[:b]][j] for o in orders if j not in o[:b])
                 for j in labels]
        m = n-b
        require(Q(worst,unit) == (1-Q(1,2**(m-1)))/2, 'deterministic')
        target = (m-2+Q(1,2**(m-1)))/(2*n)
        require(Q(total,unit*n) == target and all(Q(x,unit*len(orders)) == target
                                                for x in mixed), 'minimax')
        print(json.dumps(dict(n=n,b=b,worst=str(Q(worst,unit)),mixed=str(target))))


if __name__ == '__main__':
    for size in range(2,6):
        check(size)
