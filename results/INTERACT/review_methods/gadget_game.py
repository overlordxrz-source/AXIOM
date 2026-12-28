"""the gadget in the exact game over F_3, L = 3: fresh family (exactly one live place, A and B anything) against the twin's family
(a superset of the true one: exactly one live place l, e_{y_l} in span(A, B), no other e_{y_k}, A and B independent)"""
from game import solve
from lin import reduce_rows, in_span, rank
import itertools
p = 3; L = 3; N = L + 2
supps = [[0, 1 + i] for i in range(L) for _ in range(2)] + [list(range(1, L + 2))] * 2; q = [1] + [0] * (N - 1)
def live(vs): return [i for i in range(L) if rank([vs[2 * i], vs[2 * i + 1]], p) == 2]
def hits(vs):
    B = reduce_rows([vs[2 * L], vs[2 * L + 1]], p); return [k for k in range(L) if in_span(B, [1 if j == 1 + k else 0 for j in range(N)], p)]
fresh = lambda vs: len(live(vs)) == 1
twin = lambda vs: (lambda lv, h: len(lv) == 1 and h == lv and rank(vs[2 * L:], p) == 2)(live(vs), hits(vs))
for name, fam in (("fresh", fresh), ("twin", twin)):
    W, E, n = solve(supps, N, q, 2, p, fam); print(f"gadget L = {L} over F_3, {name}: W = {W}, E = {E} ({float(E):.3f}), worlds {n}", flush=True)
