"""AXIOM exploratory checks for the pair obstruction note. Python 3.9+, standard
library only. No external data, randomness, network, writes or registered runs.

The Boolean enumeration and the F010 grid are small stress tests. They do not
verify the continuous proof or constitute evidence of learned transfer.
"""
from collections import Counter
from itertools import combinations, combinations_with_replacement, product


def check(test):
    if not test:
        raise AssertionError("failed check")


def leaf_cost(rows):
    """Direct min over actions of max loss, for a nonempty list of rows."""
    return min(max(costs) for costs in zip(*rows))


def pattern(a, b):
    return tuple(x if x == y else None for x, y in zip(a, b))


def add_row(tab, row, weight):
    if weight > tab.get(row, 0):
        tab[row] = weight


def trees(alphabet):
    """All depth-two no-repeat readers of three attributes."""
    for root in range(3):
        for second in product([i for i in range(3) if i != root],
                              repeat=len(alphabet)):
            yield root, dict(zip(alphabet, second))


def table_cost(tab, tree):
    root, second = tree
    return max((w for row, w in tab.items()
                if row[root] is not None and row[second[row[root]]] is not None),
               default=0)


def direct_cost(data, tree, loss):
    root, second = tree
    leaves = {}
    for i, x in enumerate(data):
        branch = x[root]
        leaves.setdefault((branch, x[second[branch]]), []).append(i)
    return max(loss(indices) for indices in leaves.values())


def signatures(pos, neg):
    return Counter("".join("1" if x != y else "0" for x, y in zip(a, b))
                   for a in pos for b in neg)


def boolean_checks():
    words = list(product(range(2), repeat=3))
    readers = list(trees(range(2)))
    check(len(readers) == 12)
    n_tasks = n_tests = 0
    examples = [
        ({"001", "110"}, {"000", "010", "100"}, {0, 1}),
        ({"000", "111"}, {"001", "010", "100"}, set())
    ]
    check(signatures(*examples[0][:2]) == signatures(*examples[1][:2])
          == Counter(["001", "010", "011", "100", "101", "110"]))
    counts = {}
    for status in product((-1, 0, 1), repeat=len(words)):
        # -1 means absent from this particular problem.
        data = [w for i, w in enumerate(words) if status[i] != -1]
        if not data:
            continue
        labels = [s for s in status if s != -1]
        rows = [(y, 1-y) for y in labels]
        table = {}
        for i, j in combinations(range(len(data)), 2):
            if labels[i] != labels[j]:
                add_row(table, pattern(data[i], data[j]), 1)
        roots = set()
        for tree in readers:
            direct = direct_cost(data, tree,
                                 lambda ids: leaf_cost([rows[i] for i in ids]))
            check(direct == table_cost(table, tree))
            if direct == 0:
                roots.add(tree[0])
            n_tests += 1
        n_tasks += 1
        cases = tuple({"".join(map(str, x)) for x, y in zip(data, labels) if y == v}
                      for v in (1, 0))
        for num, (pos, neg, expected) in enumerate(examples, 1):
            if cases == (pos, neg):
                check(roots == expected)
                counts[num] = sorted(i+1 for i in roots)
    check(n_tasks == 6560 and len(counts) == 2)
    print("Boolean tasks:", n_tasks, "depth-two reader comparisons:", n_tests)
    print("Perfect first reads at budget two (1-based):", dict(sorted(counts.items())))


def insertion_cost(world, t, weights):
    return tuple(sum(w * max(0, x-t if i < j else t-x)
                     for i, (x, w) in enumerate(zip(world, weights)))
                 for j in range(4))


def insertion_checks():
    # Prices and t have denominator 8. Weights have denominator 16.
    # Every loss below is in units of 1/128, so integer comparisons are exact.
    alphabet = (0, 4, 8)
    worlds = list(combinations_with_replacement(alphabet, 3))
    readers = list(trees(alphabet))
    check(len(worlds) == 10 and len(readers) == 24)
    count = comparisons = transfers = 0
    variants = [(4, 2, 1), (1, 1, 1), (1, 2, 6)]
    costs = [[[insertion_cost(x, t, w) for x in worlds] for t in range(9)]
             for w in variants]
    pairs = [{(i, j): max(leaf_cost([rows[i], rows[j]]) for rows in grid)
              for i, j in combinations(range(len(worlds)), 2)}
             for grid in costs]
    for mask in range(1, 1 << len(worlds)):
        indices = [i for i in range(len(worlds)) if mask >> i & 1]
        data = [worlds[i] for i in indices]
        tabs, values = [], []
        for grid, dist in zip(costs, pairs):
            for rows in grid:
                losses = [rows[i] for i in indices]
                direct = leaf_cost(losses)
                two = max(leaf_cost([a, b])
                          for a, b in combinations_with_replacement(losses, 2))
                check(direct == two)
                count += 1
            tab = {}
            for i, j in combinations(indices, 2):
                add_row(tab, pattern(worlds[i], worlds[j]), dist[i, j])
            tabs.append(tab)
            def at_leaf(ids):
                return max(leaf_cost([rows[indices[i]] for i in ids]) for rows in grid)
            scores = []
            for tree in readers:
                direct = direct_cost(data, tree, at_leaf)
                check(direct == table_cost(tab, tree))
                scores.append(direct)
                comparisons += 1
            values.append(scores)
        for i, j in product(range(len(tabs)), repeat=2):
            if i == j:
                continue
            a, b = tabs[i], tabs[j]
            delta = max((abs(a.get(k, 0) - b.get(k, 0)) for k in a.keys() | b.keys()),
                        default=0)
            src, dst = values[i], values[j]
            check(max(abs(s-t) for s, t in zip(src, dst)) <= delta)
            optimum = min(src)
            worst = max(t for s, t in zip(src, dst) if s == optimum)
            check(worst - min(dst) <= 2 * delta)
            transfers += 1
    print("Insertion subset/weight/threshold comparisons:", count)
    print("Insertion depth-two reader comparisons:", comparisons)
    print("Ordered changes of weights checked for transfer bounds:", transfers)


if __name__ == "__main__":
    boolean_checks()
    insertion_checks()
    # Each pair has a common zero-loss action. The triple has none.
    triple = [(0, 0, 1), (1, 0, 0), (0, 1, 0)]
    check(leaf_cost(triple) == 1 and max(map(leaf_cost, combinations(triple, 2))) == 0)
    print("Noninterval control: pair loss 0, full loss 1, as intended.")
    print("PASS")
