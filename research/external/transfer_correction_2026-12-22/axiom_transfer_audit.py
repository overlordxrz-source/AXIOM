"""AXIOM, Dec 22. Post-hoc audit of the Dec 20 pair note. Python 3.9+.

No imports from the original checker. Fixed finite grids, no data files.
Run with python3 axiom_transfer_audit.py. All losses are integers in 1/128.
"""
from collections import Counter
from itertools import combinations, combinations_with_replacement, permutations, product


def require(condition):
    if not condition:
        raise AssertionError("Audit mismatch")


def features(pos, neg):
    counts = tuple(tuple(sum(w[k] == '1' for w in group)
                         for k in range(len(pos[0]))) for group in (pos, neg))
    masks = sorted(int(p, 2) ^ int(n, 2) for p in pos for n in neg)
    return counts, masks


def depth(pos, neg, left):
    if not pos or not neg:
        return 0
    if not left:
        return float("inf")
    return 1 + min(max(depth([p for p in pos if p[k] == b],
                             [n for n in neg if n[k] == b], left - {k})
                       for b in "01") for k in left)


def puzzles():
    old = [(("001", "110"), ("000", "010", "100")),
           (("000", "111"), ("001", "010", "100"))]
    new = [(("0000", "0011"), ("0001", "0100", "0101", "1010")),
           (("0000", "0011"), ("0001", "0100", "0110", "1001"))]
    for tasks, expected, same in [(old, [2, 3], False), (new, [3, 2], True)]:
        f, g = (features(*t) for t in tasks)
        require(f[1] == g[1] and (f[0] == g[0]) == same)
        require([depth(p, n, set(range(len(p[0])))) for p, n in tasks] == expected)
        print("Counts, masks, depths:", f[0], g[0], f[1], expected)


def price_loss(x, w, t, j):
    return sum(w[i] * abs(v-t) for i, v in enumerate(x)
               if (i < j and v > t) or (i >= j and v < t))


def audit():
    worlds = list(combinations_with_replacement([0, 4, 8], 3))
    weights = [(4, 2, 1), (1, 1, 1), (1, 2, 6)]
    names = ("decreasing", "equal", "increasing")
    # Cache the direct minimax cost of every nonempty possible leaf.
    subsets = {s: [i for i in range(10) if s >> i & 1] for s in range(1, 1024)}
    leaves = {0: (0, 0, 0)}
    for s, ids in subsets.items():
        leaves[s] = tuple(max(min(max(price_loss(worlds[i], w, t, j) for i in ids)
                                  for j in range(4)) for t in range(9)) for w in weights)

    # Build complete depth-two trees by grouping inputs by their actual transcripts.
    trees = []
    for root in range(3):
        for choices in product(sorted({0, 1, 2} - {root}), repeat=3):
            cells = {}
            for i, x in enumerate(worlds):
                a = x[root]
                b = x[choices[a // 4]]
                cells[a, b] = cells.get((a, b), 0) | 1 << i
            trees.append(tuple(cells.values()))
    require(len(trees) == 24)
    tally, types = Counter(), Counter()
    for s, ids in subsets.items():
        scores = [tuple(max(leaves[cell & s][w] for cell in tree) for tree in trees)
                  for w in range(3)]
        rows = {}
        for i, j in combinations(ids, 2):
            key = tuple(a if a == b else None for a, b in zip(worlds[i], worlds[j]))
            cost = leaves[(1 << i) | (1 << j)]
            rows[key] = tuple(max(a, b) for a, b in zip(rows.get(key, (0,)*3), cost))
        # With two distinct queries, pairs agreeing on fewer than two can't survive.
        live = [r for key, r in rows.items() if key.count(None) <= 1]
        for a, b in permutations(range(3), 2):
            tally["transfers"] += 1
            src, dst = scores[a], scores[b]
            m, n = min(src), min(dst)
            transferred = [y for x, y in zip(src, dst) if x == m]
            H = max((r[b] for r in rows.values()), default=0)
            delta = max((abs(r[b] - r[a]) for r in rows.values()), default=0)
            require(H == leaves[s][b])
            require(max(transferred) - n <= 2 * delta)
            if H > 0:
                tally["positive pair cost"] += 1
                tally["2delta >= largest pair cost"] += 2 * delta >= H
            if delta > 0:
                tally["positive delta"] += 1
                tally["2delta >= worst available reader"] += 2 * delta >= max(dst)
            spread = max(dst) - n
            tally["positive reader spread"] += spread > 0
            tally["2delta < reader spread"] += 2 * delta < spread
            tally["positive delta and 2delta < reader spread"] += delta > 0 and 2 * delta < spread
            # This certificate uses only the source optimum and the surviving rows.
            L = min(r[b] for r in live if r[a] >= m) if m else 0
            U = max((r[b] for r in live if r[a] <= m), default=0)
            require(L <= n <= max(transferred) <= U)
            tally["certificate endpoints both attained"] += (L, U) == (n, max(transferred))
            if n > 0:
                tally["unavoidable positive loss"] += 1
                kind = ("all" if max(transferred) == n else
                        "some" if min(transferred) == n else "none")
                types[names[a], names[b], kind] += 1
                tally[kind] += 1
                require(m == n == 2)
                require(kind == ("all" if b == 1 else "some" if a == 1 else "none"))
            else:
                require(m == max(transferred) == 0)
    for k, v in tally.items():
        print(k, v)
    for k, v in sorted(types.items()):
        print(k, v)
    require(tally["transfers"] == 6138)


def bit_control(u, v):
    # All bit vectors are possible. Read one bit. A coordinate is then
    # requested, with loss equal to its weight for an incorrect bit.
    def tree_losses(w):
        return [max(w[:i] + w[i+1:]) for i in range(len(w))]
    # A pair differing on a nonempty proper subset can survive a read.
    d = len(u)
    rows = [(max(u[j] for j in J), max(v[j] for j in J))
            for k in range(1, d) for J in combinations(range(d), k)]
    s, t = tree_losses(u), tree_losses(v)
    m = min(s)
    low = min(y for x, y in rows if x >= m)
    high = max(y for x, y in rows if x <= m)
    gap = max(y for x, y in zip(s, t) if x == m) - min(t)
    return gap, high - low, 2 * max(abs(x-y) for x, y in zip(u, v))


if __name__ == "__main__":
    puzzles()
    audit()
    require(bit_control((2, 2), (1, 3)) == (2, 2, 2))
    require(bit_control((3, 2, 1), (4, 1, 3)) == (0, 2, 4))
    print("Both off-grid controls passed.")
