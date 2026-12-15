"""Exact decision tree and Horn subset attacks. Run without -O."""
from functools import cache
from itertools import combinations, product
from fractions import Fraction as Q


@cache
def solve(prices):
    # Costs summed over completions. Last label is veto.
    @cache
    def visit(state):
        if state[-1] == 0 or not any(state[:-1]) or (
            state[-1] == 1 and 1 in state[:-1]
        ):
            return 0, ()
        costs = {}
        for j, value in enumerate(state):
            if value == -1:
                costs[j] = prices[j] * 2**state.count(-1) + sum(
                    visit(state[:j] + (x,) + state[j+1:])[0] for x in (0, 1))
        best = min(costs.values())
        return best, tuple(i for i in costs if costs[i] == best)
    total, roots = visit((-1,) * len(prices))
    return Q(total, 2**len(prices)), roots


def check():
    cases = pairs = misses = 0
    for n in range(1, 5):
        vectors = list(combinations(range(5, 10), n))
        for a, t, s in product(vectors, range(5, 11), range(5, 11)):
            val, roots = solve(a + (t, s))
            assert roots == (n+1,) and val == s + sum(
                Q(c, 2**i) for i, c in enumerate(sorted(a+(t,)), 1))
            cases += 1
        assert n+1 not in solve(vectors[0]+(5, 1000))[1]
        for a, b in combinations(vectors, 2):
            for i, (x, y) in enumerate(zip(a, b), 1):
                if x == y:
                    continue
                t = Q(x+y, 2)
                p, q = a+(t, 5), b+(t, 5)
                loss = solve(tuple(u+v for u,v in zip(p,q)))[0] - solve(p)[0] - solve(q)[0]
                pairs += 1
                if loss < 2 * Q(abs(x-y), 2**(i+2)):
                    if not misses:
                        print('first miss in ticks', p, q, i, loss)
                    misses += 1
    print('root/value checks', cases, 'flip controls', n, 'pair-coordinate checks', pairs, 'misses', misses)


def horn():
    rules = [('', 'x'), ('', 'y'), ('x', 'a'), ('y', 'b')]
    def minimum(goals):
        for k in range(len(rules)+1):
            for subset in combinations(rules, k):
                known = set()
                for _ in range(k):
                    for body, head in subset:
                        if known.issuperset(body):
                            known.add(head)
                if known.issuperset(goals):
                    return k
    costs = [[minimum(g+h) for g in 'ab'] for h in ('', 'x', 'y')]
    assert costs == [[2,2],[2,3],[3,2]]
    assert {minimum(g)+minimum(h) for g in 'ab' for h in 'xy'} == {3}
    print('DAG', costs, 'tree joint cost 3')


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('requires assertions')
    check()
    horn()
