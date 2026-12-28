"""Finite tests using integer row operations and exact bit decisions."""
from functools import lru_cache
from itertools import product, combinations
import sys


def decisions(rows):
    # Rows are (inspectable entries, F answer, G answer).
    @lru_cache(None)
    def depth(group, targets):
        if len({tuple(rows[i][t] for t in targets) for i in group}) == 1:
            return 0
        return 1 + min(max(depth(branch, targets) for branch in split)
                       for split in splits(group))

    def splits(group):
        for j in range(len(rows[0][0])):
            split = [tuple(i for i in group if rows[i][0][j] == v)
                     for v in (0, 1)]
            if all(split):
                yield split

    @lru_cache(None)
    def finish_first(group, t, budget):
        if depth(group, (t,)) == 0:
            return depth(group, (3-t,))
        return 1 + min(max(finish_first(branch, t, budget-1) for branch in split)
                       for split in splits(group)
                       if all(depth(branch, (t,)) < budget for branch in split))

    whole = tuple(range(len(rows)))
    a, b = [depth(whole, (t,)) for t in (1, 2)]
    return a, b, depth(whole, (1, 2)), finish_first(whole, 1, a), finish_first(whole, 2, b)


def truth_tests():
    cube = tuple(product((0, 1), repeat=3))
    switch = [(x, x[0] if x[2] else x[1], x[0]) for x in cube]
    tied = [((a, b, a & b), a & b, a | b) for a, b in product((0, 1), repeat=2)]
    same = [(x, x[0] if x[2] else x[1], x[0] if x[2] else x[1]) for x in cube]
    for rows, label, expected in ((switch, "switch", (2,1,3,3,3)),
                                  (tied, "AND-OR", (1,2,2,3,2)),
                                  (same, "same target control", (2,2,2,2,2))):
        result = decisions(rows)
        assert result == expected, (label, result)
        print(label, result)
    leaves = set()
    for x, f, g in switch:
        observed = {0:x[0], 2:x[2]}
        if not x[2]:
            observed[1] = x[1]
        possible = [(v,w) for y,v,w in switch if all(y[j]==b for j,b in observed.items())]
        assert set(possible) == {(f,g)}
        leaves.add((len(observed), len(set(w for _,w in possible))-1))
    assert leaves == {(2,0),(3,0)}
    print("a-first switch (depth, remaining G):", sorted(leaves))


def reduce_row(row, basis):
    for pivot, other in basis:
        a, b = other[pivot], row[pivot]
        if b:
            row = tuple(a*x-b*y for x,y in zip(row,other))
    return row


def test_sums(r, length, collapse=False):
    # Delete observed entries when testing whether a perturbation
    # satisfying the two laws can change an answer.
    n = 2*r + length
    p, q = (1,)*r + (0,)*(r+length), (0,)*r + (1,)*r + (0,)*length
    weights = (1,)*length if collapse else tuple(range(1, length+1))
    laws = (p[:2*r] + (-1,)*length, q[:2*r] + tuple(-x for x in weights))
    all_rows = set(range(n))
    cheapest = [set(), set()]
    costs = [n+1]*5
    dedicated = (set(range(r)), set(range(r, 2*r)))
    for size in range(2*r+1):
        for names in combinations(range(n), size):
            remain = tuple(all_rows.difference(names))
            def restricted(row):
                return tuple(row[j] for j in remain)
            basis = []
            for law in laws:
                reduced = reduce_row(restricted(law), basis)
                if any(reduced):
                    basis.append((next(i for i,v in enumerate(reduced) if v), reduced))
            a,b = [not any(reduce_row(restricted(row),basis)) for row in (p,q)]
            for j, works in enumerate((a,b)):
                if works and size <= costs[j]:
                    costs[j] = size
                    cheapest[j].add(names)
            if a and b:
                costs[2] = min(size, costs[2])
                for j in range(2):
                    if any(set(plan).issubset(names) for plan in cheapest[j]):
                        costs[3+j] = min(size, costs[3+j])
    if collapse:
        assert costs == [r]*5, costs
        return costs
    expected = [r,r,length] + [2*r if length > r else r]*2
    assert costs == expected, (r, length, costs)
    for i, block in enumerate(dedicated):
        predicted = {tuple(sorted(block))}
        if length == r:
            predicted.add(tuple(range(2*r,n)))
        assert cheapest[i] == predicted
    return costs


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Assertions required")
    print("Order of costs: F, G, both, optimal F first, optimal G first")
    truth_tests()
    print("Equal-weight mutation", test_sums(2, 3, collapse=True))
    cases = [(2,3)] if sys.argv[1:] == ["small"] else [
        (r,length) for r in range(2,5) for length in range(r,2*r+1)]
    for r,length in cases:
        print("r and J", r, length, test_sums(r,length))
    print("Cases completed", len(cases))
