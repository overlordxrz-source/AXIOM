"""Small exact checks for inspection-note.md. Python 3, standard library only."""
from functools import lru_cache
from itertools import combinations, product
import sys

TARGET = (1, 1, 1, 2, 0)
SUBMITTED = frozenset(("P1", "U1", "V1"))


def readings(m, h, bits, spacing=2):
    rows = {f"P{i}": (1, 1 if h == i else i+1, 0, 0, 0)
            for i in range(1, m+1)}
    rows.update(A=(0, 0, 1, 0, 0), B=(0, 0, 0, 1, 0))
    for j, bit in enumerate(bits, 1):
        rows[f"U{j}"] = (0, 0, 0, spacing*j, 1)
        rows[f"V{j}"] = (0, 0, 1, spacing*j+2+bit, 1)
    return rows


def spans(rows, target):
    """Integer elimination. The final row is dependent iff it reduces to zero."""
    basis = []
    for row in [*rows, target]:
        for p, other in basis:
            if row[p]:
                a, b = other[p], row[p]
                row = tuple(a*x - b*y for x, y in zip(row, other))
        if any(row):
            basis.append((next(k for k, x in enumerate(row) if x), row))
    return not any(row)


def support(rows):
    return {name: tuple(k for k, x in enumerate(row) if x)
            for name, row in rows.items()}


def plans(rows):
    for size in (1, 2, 3):
        work = frozenset(frozenset(names) for names in combinations(rows, size)
                         if spans([rows[k] for k in names], TARGET))
        assert not work or size == 3, (size, work)
    assert work
    return work


def query_depth(outputs, columns, task):
    @lru_cache(None)
    def cost(state):
        first = outputs[state[0]]
        if task == "one":
            if any(all(plan in outputs[i] for i in state) for plan in first):
                return 0
        elif all(outputs[i] == first for i in state):
            return 0
        scores = []
        for col in columns:
            same = tuple(i for i in state if col[i] == col[state[0]])
            if len(same) == len(state):
                continue
            different = tuple(i for i in state if col[i] != col[state[0]])
            scores.append(1+max(cost(same), cost(different)))
        return min(scores)
    return cost(tuple(range(len(outputs))))


def case(m, n):
    results, visible, lookups = [], None, []
    for h in range(1, m+1):
        for bits in product((0, 1), repeat=n):
            rows = readings(m, h, bits)
            if visible is None:
                visible = support(rows)
            assert visible == support(rows)
            assert all(not spans([x], y) for x, y in combinations(rows.values(), 2))
            winners = plans(rows)
            predicted = {frozenset((f"P{h}", "A", "B"))}
            predicted.update(frozenset((f"P{h}", f"U{j}", f"V{j}"))
                             for j, bit in enumerate(bits, 1) if bit == 0)
            assert winners == predicted, (m, h, bits, winners, predicted)
            results.append(winners)
            lookups.append([rows[f"P{i}"][1] for i in range(1, m+1)]
                           + [rows[f"V{j}"][3] for j in range(1, n+1)])
    columns = tuple(zip(*lookups))
    assert all(len(set(col)) == 2 for col in columns)
    tasks = {"one": results, "count": list(map(len, results)), "list": results,
             "test": [SUBMITTED in result for result in results]}
    depths = tuple(query_depth(out, columns, name) for name, out in tasks.items())
    assert depths == (m-1, n, m-1+n, 2), (m, n, depths)
    print(m, n, len(results), *depths)
    return len(results)


def controls():
    assert support({"r": (2, 0, 0)}) != support({"r": (2, 1, 0)})
    assert support({"r": (1, 0)}) != support({"r": (1, 1)})
    true = plans(readings(2, 1, (0,)))
    assert SUBMITTED in true and frozenset(("P1", "A", "B")) in true
    assert SUBMITTED not in plans(readings(2, 1, (1,)))
    assert SUBMITTED not in plans(readings(2, 2, (0,)))
    cross = frozenset(("P1", "U2", "V1"))
    assert cross not in plans(readings(2, 1, (1, 1)))
    assert cross in plans(readings(2, 1, (1, 1), spacing=1))
    print("Controls passed. Binary zero positions leak. Wrong P and inactive pair fail.")
    print("Spacing 1 creates the spurious P1 U2 V1 plan. Spacing 2 excludes it.")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run without -O so assertions are active.")
    controls()
    print("m n menus one count list test-P1-U1-V1")
    grid = [(2, 1)] if sys.argv[1:] == ["small"] else product(range(2, 6), range(1, 5))
    print("Total menus checked:", sum(case(m, n) for m, n in grid))
