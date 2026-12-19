"""X8 gate (exploratory, before any design): does a generic MILP solver (HiGHS via scipy.milp) already get
'structured' families for free (root node, small time) versus a specialised certified algorithm?
Run with /opt/homebrew/bin/python3 (scipy 1.17.1, networkx)."""
import time, json, numpy as np, networkx as nx
from scipy.optimize import milp, LinearConstraint, Bounds
from scipy.sparse import lil_matrix, csr_matrix
from scipy.sparse.csgraph import min_weight_full_bipartite_matching
rng = np.random.default_rng(1)
def solve(c, A, lo, hi, integ=True):
    t = time.perf_counter(); r = milp(c, constraints=LinearConstraint(A, lo, hi), integrality=np.ones(len(c)) if integ else None, bounds=Bounds(0, 1))
    return r, time.perf_counter() - t
out = []
# (a) assignment n=150 (TU)
n = 150; W = rng.integers(1, 1000, (n, n)); A = lil_matrix((2 * n, n * n))
for i in range(n):
    for j in range(n): A[i, i * n + j] = 1; A[n + j, i * n + j] = 1
r, t = solve(W.ravel().astype(float), csr_matrix(A), 1, 1)
t0 = time.perf_counter(); rr, cc = min_weight_full_bipartite_matching(csr_matrix(W.astype(float))); t1 = time.perf_counter() - t0
out.append(dict(family='assignment n=150', milp_obj=r.fun, nodes=getattr(r, 'mip_node_count', None), milp_s=round(t, 3), special_obj=float(W[rr, cc].sum()), special_s=round(t1, 4)))
# (b) general (non-bipartite) max-weight matching, random graph n=120 p=.15
G = nx.gnp_random_graph(120, .15, seed=2); E = list(G.edges()); w = rng.integers(1, 100, len(E)).astype(float)
A = lil_matrix((120, len(E)))
for k, (u, v) in enumerate(E): A[u, k] = 1; A[v, k] = 1
r, t = solve(-w, csr_matrix(A), 0, 1)
for k, (u, v) in enumerate(E): G[u][v]['weight'] = w[k]
t0 = time.perf_counter(); Mt = nx.max_weight_matching(G); t1 = time.perf_counter() - t0
rl, _ = solve(-w, csr_matrix(A), 0, 1, integ=False)
out.append(dict(family='general matching n=120', milp_obj=-r.fun, lp_relax=-rl.fun, nodes=getattr(r, 'mip_node_count', None), milp_s=round(t, 3), special_obj=float(sum(G[u][v]['weight'] for u, v in Mt)), special_s=round(t1, 3)))
# (c) 2-SAT feasibility as 0-1 program, n=3000 vars, m = 0.95 n clauses (near threshold n)
nv = 3000; m = int(.95 * nv); cl = [(int(rng.integers(nv)), bool(rng.integers(2)), int(rng.integers(nv)), bool(rng.integers(2))) for _ in range(m)]
A = lil_matrix((m, nv)); lo = np.zeros(m)
for k, (a, sa, b, sb) in enumerate(cl):
    # literal = x if positive else 1-x ; sum literals >= 1
    A[k, a] += 1 if sa else -1; A[k, b] += 1 if sb else -1; lo[k] = 1 - (0 if sa else 1) - (0 if sb else 1)
r, t = solve(np.zeros(nv), csr_matrix(A), lo, np.inf)
D = nx.DiGraph(); lit = lambda v, s: 2 * v + (0 if s else 1)
t0 = time.perf_counter()
for a, sa, b, sb in cl: D.add_edge(lit(a, not sa), lit(b, sb)); D.add_edge(lit(b, not sb), lit(a, sa))
comp = {u: i for i, S in enumerate(nx.strongly_connected_components(D)) for u in S}
sat = all(comp.get(2 * v, -1) != comp.get(2 * v + 1, -2) or (2 * v) not in comp for v in range(nv)); t1 = time.perf_counter() - t0
out.append(dict(family='2-SAT n=3000 m=.95n', milp_status=r.status, nodes=getattr(r, 'mip_node_count', None), milp_s=round(t, 3), special_sat=sat, special_s=round(t1, 3)))
for o in out: print(json.dumps(o))
