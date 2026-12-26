"""Small exact checks for the F010 review. Run with Python 3.10+ and no packages.

These finite games restrict the adversary. Their values give lower bounds.
The separate reader check uses the run lemma on a finite sample of inputs.
"""
from fractions import Fraction as F
from functools import lru_cache
from itertools import combinations, combinations_with_replacement
from math import lcm


def V(m, mixed):
    x = F(1, 2**m)
    return (1-x) / (8 if mixed else 6-4*x)


def target(n, k, mixed):
    return 1 / (2**k / V(n-k, mixed) + (2**k // 3) / V(1, mixed))


def stress_cases(n, k, mixed):
    """Fix a common profile and include both endpoint completions of each block."""
    d = target(n, k, mixed)
    w = [F(0)] + [d * (2**j // 3) / V(1, mixed) for j in range(1, k+1)]
    w += [F(1)] * (n+1-k)
    assert w == sorted(w)
    lists, thresholds = {tuple(w[1:-1])}, set()
    for i, j in [(i, i) for i in range(1, k+1)] + [(k+1, n)]:
        lo, hi = w[i-1], w[j+1]
        for x in (lo, hi):
            lists.add(tuple(w[1:i] + [x] * (j-i+1) + w[j+1:-1]))
        m = j-i+1
        theta = F(1, 2) if mixed else F(1) / (3-F(2, 2**m))
        thresholds.add(lo + (hi-lo)*theta)
    return sorted(lists), sorted(thresholds)


def two_actions(actions):
    """Minimize the largest loss using at most two actions, exactly."""
    best = min(max(a) for a in actions)
    for a, b in combinations(actions, 2):
        lines = [(u, v-u) for u, v in zip(a, b)]
        for (u, a1), (v, b1) in combinations(lines, 2):
            if a1 == b1:
                continue
            t = F(v-u, a1-b1)
            if 0 < t < 1:
                best = min(best, max(c+t*s for c, s in lines))
    return best


def slot_game(rows, mixed):
    """Rows are lists, columns are slots. No run formula is used here."""
    columns = list(zip(*rows))
    upper = min(map(max, columns))
    if not mixed or upper == max(map(min, rows)):
        return upper
    upper = two_actions(columns)
    lower = -two_actions([[-c for c in row] for row in rows])
    # Matching primal and dual bounds certify that the support limit is harmless.
    assert upper == lower, (lower, upper)
    return upper


def solve(n, k, mixed, lists, thresholds):
    """Backward induction, directly from the insertion loss."""
    scale = lcm(*(x.denominator for a in lists for x in a),
                *(t.denominator for t in thresholds))
    world = [tuple(int(scale*x) for x in a) for a in lists]
    costs = []
    for threshold in thresholds:
        t = int(scale*threshold)
        costs.append([tuple(sum(2**(n-i) * max(0, x-t if i <= j else t-x)
                                for i, x in enumerate(a, 1)) for j in range(n+1))
                      for a in world])

    @lru_cache(None)
    def value(seen, ids):
        if len(ids) == 1:
            return 0
        if seen.bit_count() == k:
            return max(slot_game([c[q] for q in ids], mixed) for c in costs)
        return min(read(i, seen, ids) for i in range(n) if not seen & (1 << i))

    def read(i, seen, ids):
        groups = {}
        for q in ids:
            groups.setdefault(world[q][i], []).append(q)
        return max(value(seen | (1 << i), tuple(g)) for g in groups.values())

    return [F(read(i, 0, range(len(world))), scale*2**(n+1)) for i in range(n)]


def reader(a, k, mixed):
    """Implement the two rounds, then price the actual runs by Lemma 2.1."""
    n = len(a)
    w = (F(0),) + a + (F(1),)
    known = set(range(k, 0, -2))
    options = set(range(1, k+2)) - known

    def run(i, j):
        return (w[j] - w[i]) * V(j-i-1, mixed) / 2**i

    def omit_cost(j):
        return run(j-1, n+1 if j == k+1 else j+1)

    skip = min(options, key=lambda j: (omit_cost(j), j))
    queried = sorted(known | (options - {skip}))
    assert len(queried) == k and max(queried) <= n
    return max(run(i, j) for i, j in zip([0]+queried, queried+[n+1]))


def main():
    if not __debug__:
        raise RuntimeError("Run without -O so that the checks are enabled.")
    total = checks = 0
    for n in range(2, 7):
        grid = list(combinations_with_replacement([F(i, 4) for i in range(5)], n))
        for k in range(1, n):
            for mixed in (False, True):
                lists, thresholds = stress_cases(n, k, mixed)
                d = target(n, k, mixed)
                roots = solve(n, k, mixed, lists, thresholds)
                assert min(roots) == d, (n, k, mixed, roots, d)
                assert max(reader(a, k, mixed) for a in grid+lists) == d
                total += 1
                checks += len(grid)+len(lists)
                print(n, k, 'random slot' if mixed else 'fixed slot rule', d)
    # Controls independent of formula-derived test inputs.
    grid = list(combinations_with_replacement([F(0), F(1,5), F(2,5), F(1)], 3))
    roots = solve(3, 2, False, grid, [F(i, 10) for i in range(11)])
    assert roots[1] == F(1, 40) and min(roots[0], roots[2]) > F(1, 40), roots
    print('Control with first query fixed to ranks 1, 2, 3:', *roots)
    print('Finite games:', total, 'Reader evaluations (including repeats):', checks)

    def cubic(x):
        return 63280*x**3 - 4624*x**2 + 116*x - 1
    lo, hi = F('0.0253569781053862'), F('0.0253569781053863')
    assert cubic(lo) < 0 < cubic(hi)
    assert not (cubic(lo)+1 < 0 < cubic(hi)+1)
    assert 9248**2 - 4*189840*116 < 0
    print('Cubic root bracket verified. Altered constant rejected.')


if __name__ == '__main__':
    main()
