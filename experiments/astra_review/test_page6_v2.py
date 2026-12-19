"""Astra's stronger page-6 construction. m >= 3: m-1 branches h < b_i < s_i < t_i sharing h; lam_h = 1/2, others 1.
Problem B = A plus the single relation b_1 < s_2. Claims: every batch of size < m loses 1/6 if h not in it, 1/4 if
h in it, identically in A and B; batch {h, t_1, b_2..b_{m-1}} loses 1/2 in A, 1/4 in B; A, B connected, non-isomorphic.
Positive control: poset_game2 agrees with the earlier brute-force solver (poset_game) on small cases."""
import sys, time, itertools
sys.path.insert(0, 'experiments/astra_review')
import poset_game, poset_game2
from fractions import Fraction as Q
import networkx as nx
# control: new solver == old solver
for rel, lam, g, Ys in [([(0, 1), (1, 2), (2, 3)], [1] * 4, 4, [(), (0,), (0, 2), (0, 1)]),
                        ([(0, 1), (1, 2), (1, 3), (2, 3)], [1, 2, 1, 2], 8, [(), (1,), (1, 2), (0, 3)])]:
    for Y in Ys:
        a, b = poset_game.solve(4, rel, lam, g, Y), poset_game2.solve(4, rel, lam, g, Y)
        assert a == b, (rel, Y, a, b)
print('control: poset_game2 == poset_game on 8 cases', flush=True)
def build(m, extra):
    h = 0; rel = []; idx = {}
    for i in range(1, m):
        b, s, t = 3 * i - 2, 3 * i - 1, 3 * i; idx[i] = (b, s, t); rel += [(h, b), (b, s), (s, t)]
    if extra: rel.append((idx[1][0], idx[2][1]))
    return 3 * (m - 1) + 1, rel, idx
def iso(nA, relA, nB, relB):
    GA = nx.transitive_closure(nx.DiGraph(relA)); GB = nx.transitive_closure(nx.DiGraph(relB))
    return nx.is_isomorphic(GA, GB)
g = 12
for m in map(int, sys.argv[1:]):
    n, relA, idx = build(m, False); _, relB, _ = build(m, True)
    lam = [Q(1, 2)] + [1] * (n - 1)
    print(f'm={m} n={n}: connected A {nx.is_weakly_connected(nx.DiGraph(relA))} B {nx.is_weakly_connected(nx.DiGraph(relB))}; isomorphic(A,B) {iso(n, relA, n, relB)}', flush=True)
    t = time.perf_counter()
    Y = (0, idx[1][2]) + tuple(idx[i][0] for i in range(2, m))
    print(f'  full game value A {poset_game2.solve(n, relA, lam, g)} B {poset_game2.solve(n, relB, lam, g)}', flush=True)
    print(f'  batch {Y}: A {poset_game2.solve(n, relA, lam, g, Y)}  B {poset_game2.solve(n, relB, lam, g, Y)}  [{time.perf_counter()-t:.0f}s]', flush=True)
    bad = []; cnt = 0; vals = {}
    for r in range(1, m):
        for S in itertools.combinations(range(n), r):
            a = poset_game2.solve(n, relA, lam, g, S); b = poset_game2.solve(n, relB, lam, g, S); cnt += 1
            pred = Q(1, 4) if 0 in S else Q(1, 6)
            vals[(0 in S, str(a), str(b))] = vals.get((0 in S, str(a), str(b)), 0) + 1
            if not (a == b == pred): bad.append((S, str(a), str(b), str(pred)))
    print(f'  smaller batches: {cnt}; (h in Y, A, B) -> count: {vals}; violations: {len(bad)} {bad[:5]}  [{time.perf_counter()-t:.0f}s]', flush=True)
    # every size-m batch: where do A and B differ?
    diff = []
    for S in itertools.combinations(range(n), m):
        a = poset_game2.solve(n, relA, lam, g, S); b = poset_game2.solve(n, relB, lam, g, S)
        if a != b: diff.append((S, str(a), str(b)))
    print(f'  size-{m} batches where A != B: {len(diff)} of {sum(1 for _ in itertools.combinations(range(n), m))}: {diff[:6]}  [{time.perf_counter()-t:.0f}s]', flush=True)
