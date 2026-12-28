"""Both tasks on the same input. A joint answer is a plan AND the correct count."""
from itertools import combinations, product
from check import query_depth, readings, plans
from pairs import predicted, winners


def together(data):
    outputs = [frozenset((plan, len(w)) for plan in w) for w in data.values()]
    return query_depth(outputs, tuple(zip(*data)), "one")


def shared(L):
    data = {ds: winners(ds) for ds in product(*[(1, i+1) for i in range(1, L+1)])
            if ds.count(1) >= 2}
    tried = 0
    for size in range(1, L):
        for K in combinations(range(2, L+1), size):
            depth = together({ds: w for ds, w in data.items() if ds.count(1) in K})
            one, count, listing = predicted(L, K)
            assert depth == max(one, count), (L, K, depth)
            if L % 2 == 0 and K == (L//2, L):
                print("Equal costs", L, K, "one count joint list", one, count, depth, listing)
            tried += 1
    return tried


def separate(m, n):
    data = {}
    for h in range(1, m+1):
        for bits in product((0, 1), repeat=n):
            rows = readings(m, h, bits)
            probes = tuple(rows[f"P{i}"][1] for i in range(1, m+1)) + tuple(
                rows[f"V{j}"][3] for j in range(1, n+1))
            data[probes] = plans(rows)
    assert len(data) == m * 2**n
    assert together(data) == m-1+n, (m, n)
    return 1


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run without -O so assertions are active.")
    assert together({(0,): {1}, (1,): {1, 2}}) == 1  # Common plan, different count.
    assert together({(0,): {1}, (1,): {2}}) == 1  # Same count, different plan.
    assert together({(0,): {1, 2}, (1,): {1, 3}}) == 0  # Both known, list unknown.
    print("Three controls passed.")
    print("Joint equals maximum. Pair promises checked:", sum(shared(L) for L in range(3, 8)))
    print("Joint equals sum. Split grids checked:", sum(separate(m, n) for m in range(2, 6)
                                                        for n in range(1, 5)))
