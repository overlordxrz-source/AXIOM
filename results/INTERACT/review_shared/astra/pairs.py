"""Enumerate the three-variable family in pairs.md. Shares exact routines with check.py."""
from itertools import combinations, product
from check import query_depth, spans, support
import sys

Q = (1, 0, 0)


def menu(ds):
    return [(i, 1, d) for i, d in enumerate(ds, 1)]


def winners(ds):
    rows = menu(ds)
    assert not any(spans([r], Q) for r in rows)
    return frozenset((i+1, j+1) for i, j in combinations(range(len(ds)), 2)
                     if spans([rows[i], rows[j]], Q))


def predicted(L, K):
    first = min(K)
    if first == L:
        return 0, 0, 0
    gap = min((b-a for a, b in zip(K, K[1:])), default=L+1)
    return L-first+1, L+1-gap, L if gap == 1 else L-1


def trial(L):
    menus = {}
    pattern = support(dict(enumerate(menu([1]*L))))
    for ds in product(*[(1, i+1) for i in range(1, L+1)]):
        if ds.count(1) < 2:
            continue
        rows = menu(ds)
        assert support(dict(enumerate(rows))) == pattern
        assert all(not spans([r], s) for r, s in combinations(rows, 2))
        good = [i for i, d in enumerate(ds, 1) if d == 1]
        menus[ds] = winners(ds)
        assert menus[ds] == frozenset(combinations(good, 2))
    total = 0
    for size in range(1, L):
        for K in combinations(range(2, L+1), size):
            worlds = [ds for ds in menus if ds.count(1) in K]
            choices = [menus[d] for d in worlds]
            columns = tuple(zip(*worlds))
            costs = tuple(query_depth(out, columns, name) for name, out in
                          (("one", choices), ("count", list(map(len, choices))),
                           ("list", choices)))
            assert costs == predicted(L, K), (L, K, costs, predicted(L, K))
            total += 1
            if K in ((2, L), (L-1, L), (2,), (L,)):
                print(f"L={L} sizes={K} depths={costs}")
    print(f"L={L} distinct menus={len(menus)} promises={total}")
    return len(menus), total


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run without -O so assertions are active.")
    assert winners((1, 1, 4, 5)) == {(1, 2)}
    assert winners((1, 1, 2, 2)) == {(1, 2), (3, 4)}
    print("Mutating both bad entries to 2 creates unwanted pair (3, 4).")
    print("Depth order: choose one, count, list")
    sizes = [3] if sys.argv[1:] == ["small"] else range(3, 8)
    totals = [trial(L) for L in sizes]
    print("Total distinct menus and promises:", *map(sum, zip(*totals)))
