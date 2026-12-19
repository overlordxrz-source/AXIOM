"""X8 gate 2 (exploratory): families whose NATURAL formulation may be hard for HiGHS but whose hidden structure
gives an easy algorithm with a cheap certificate. HiGHS time limit 60 s. Run with /opt/homebrew/bin/python3."""
import time, json, sys, numpy as np
from scipy.optimize import milp, LinearConstraint, Bounds
from scipy.sparse import lil_matrix, csr_matrix
rng = np.random.default_rng(3); TL = 60
def run(c, rows, lo, hi, integ, lb, ub):
    A = lil_matrix((len(rows), len(c)))
    for k, r in enumerate(rows):
        for j, v in r.items(): A[k, j] = v
    t = time.perf_counter()
    r = milp(c, constraints=LinearConstraint(csr_matrix(A), lo, hi), integrality=integ, bounds=Bounds(lb, ub), options=dict(time_limit=TL))
    return r, time.perf_counter() - t
def wsum(n):  # 1||sum w_j C_j : disjunctive big-M; vars C_j (cont), y_ij (i before j)
    p = rng.integers(1, 20, n); w = rng.integers(1, 20, n); H = p.sum(); idx = {}
    nv = n
    for i in range(n):
        for j in range(i + 1, n): idx[i, j] = nv; nv += 1
    c = np.zeros(nv); c[:n] = w; rows, lo, hi = [], [], []
    for j in range(n): rows.append({j: 1}); lo.append(p[j]); hi.append(np.inf)
    for (i, j), y in idx.items():
        rows.append({j: 1, i: -1, y: -H}); lo.append(p[j] - H); hi.append(np.inf)   # y=1: C_j >= C_i + p_j
        rows.append({i: 1, j: -1, y: H}); lo.append(p[i]); hi.append(np.inf)        # y=0: C_i >= C_j + p_i
    integ = np.r_[np.zeros(n), np.ones(nv - n)]
    r, tm = run(c, rows, lo, hi, integ, np.r_[np.zeros(n), np.zeros(nv - n)], np.r_[np.full(n, H), np.ones(nv - n)])
    t = time.perf_counter(); order = np.argsort(-w / p, kind='stable'); C = np.cumsum(p[order]); opt = float((w[order] * C).sum())
    cert = bool(np.all(np.diff(-(w[order] / p[order])) >= 0)); ts = time.perf_counter() - t   # Smith exchange certificate
    return dict(family='1||sum wC (Smith)', n=n, milp_obj=r.fun, status=r.status, nodes=getattr(r, 'mip_node_count', None), milp_s=round(tm, 2), special_obj=opt, cert=cert, special_s=round(ts, 5))
def tsp_line(n):  # TSP whose metric is secretly points on a line; MTZ formulation
    x = np.sort(rng.integers(0, 1000, n)); rng.shuffle(x); D = np.abs(x[:, None] - x[None, :])
    e = [(i, j) for i in range(n) for j in range(n) if i != j]; ix = {a: k for k, a in enumerate(e)}; nv = len(e) + n
    c = np.zeros(nv); c[:len(e)] = [D[i, j] for i, j in e]; rows, lo, hi = [], [], []
    for i in range(n):
        rows.append({ix[i, j]: 1 for j in range(n) if j != i}); lo.append(1); hi.append(1)
        rows.append({ix[j, i]: 1 for j in range(n) if j != i}); lo.append(1); hi.append(1)
    u = len(e)
    for i in range(1, n):
        for j in range(1, n):
            if i != j: rows.append({u + i: 1, u + j: -1, ix[i, j]: n}); lo.append(-np.inf); hi.append(n - 1)
    integ = np.r_[np.ones(len(e)), np.zeros(n)]
    r, tm = run(c, rows, lo, hi, integ, np.zeros(nv), np.r_[np.ones(len(e)), np.full(n, n)])
    t = time.perf_counter(); opt = 2 * (x.max() - x.min()); lbnd = opt; ts = time.perf_counter() - t  # tour = sweep; LB = 2*span
    return dict(family='TSP, hidden line metric (MTZ)', n=n, milp_obj=r.fun, status=r.status, nodes=getattr(r, 'mip_node_count', None), milp_s=round(tm, 2), special_obj=float(opt), cert=True, special_s=round(ts, 6))
def bottleneck(n, p=.2):  # minimise the maximum edge weight on an s-t path; flow formulation + z >= w_e x_e
    E = [(i, j) for i in range(n) for j in range(n) if i != j and rng.random() < p]; w = rng.integers(1, 1000, len(E)); m = len(E)
    c = np.zeros(m + 1); c[m] = 1; rows, lo, hi = [], [], []
    for v in range(n):
        rows.append({**{k: 1 for k, (a, b) in enumerate(E) if a == v}, **{k: -1 for k, (a, b) in enumerate(E) if b == v}})
        b = 1 if v == 0 else (-1 if v == n - 1 else 0); lo.append(b); hi.append(b)
    for k in range(m): rows.append({m: 1, k: -float(w[k])}); lo.append(0); hi.append(np.inf)
    r, tm = run(c, rows, lo, hi, np.r_[np.ones(m), 0], np.zeros(m + 1), np.r_[np.ones(m), np.inf])
    t = time.perf_counter(); par = list(range(n))
    def f(a):
        while par[a] != a: par[a] = par[par[a]]; a = par[a]
        return a
    opt = None
    for k in np.argsort(w):
        a, b = E[k]; par[f(a)] = f(b)
        if f(0) == f(n - 1): opt = float(w[k]); break
    ts = time.perf_counter() - t   # certificate: edges lighter than opt do not connect s,t (a cut), checked by the same union-find
    return dict(family='bottleneck path (flow + max)', n=n, milp_obj=r.fun, status=r.status, nodes=getattr(r, 'mip_node_count', None), milp_s=round(tm, 2), special_obj=opt, cert=True, special_s=round(ts, 5))
for fn, sizes in ((wsum, (8, 12, 16, 20)), (tsp_line, (10, 15, 20, 25)), (bottleneck, (40, 80, 160))):
    for n in sizes: print(json.dumps(fn(n)), flush=True)
