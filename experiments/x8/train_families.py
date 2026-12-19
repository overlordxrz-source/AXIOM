"""X8 training families (T1-T7 only). Each family: gen(n, rng) -> instance; cost(inst, sol) (minimise; inf if
infeasible); milp(inst, tl) -> dict(obj, proven, nodes, s). Instances expose only inst['attrs'] (arrays under random
names, shuffled order), inst['n'], inst['m'] and inst['sol_type']; inst['_c'] holds canonical arrays for scoring and
must never be read by a solver arm. Run with /opt/homebrew/bin/python3."""
import time, string, zlib, numpy as np
from scipy.optimize import milp, LinearConstraint, Bounds
from scipy.sparse import lil_matrix, csr_matrix
INF = float('inf')


def _names(rng, k):
    out = set()
    while len(out) < k: out.add(''.join(rng.choice(list(string.ascii_lowercase), 4)))
    return sorted(out)   # FIX (found by the blind DSL designer): list(set) order depended on PYTHONHASHSEED


def _wrap(canon, rng, sol_type, n, m=1, fam=''):
    """Attribute names and their order are random per FAMILY (stable across its instances, seeded by the family id),
    so a program can refer to an attribute, while names carry no meaning across families."""
    frng = np.random.default_rng(zlib.crc32(fam.encode()))
    keys = list(canon); nm = _names(frng, len(keys)); order = frng.permutation(len(keys))
    return dict(attrs={nm[i]: canon[keys[i]] for i in order}, n=n, m=m, sol_type=sol_type, _c=canon)


def _solve(c, rows, lo, hi, integ, lb, ub, tl):
    A = lil_matrix((len(rows), len(c)))
    for k, r in enumerate(rows):
        for j, v in r.items(): A[k, j] += v
    t = time.perf_counter()
    r = milp(np.asarray(c, float), constraints=LinearConstraint(csr_matrix(A), lo, hi), integrality=integ, bounds=Bounds(lb, ub), options=dict(time_limit=tl))
    return dict(obj=None if r.x is None else float(r.fun), proven=r.status == 0, nodes=getattr(r, 'mip_node_count', None), s=time.perf_counter() - t)


def _perm_ok(sol, n):
    return sorted(sol) == list(range(n))


def _disj(p, tl, w=None, d=None):
    n = len(p); H = int(p.sum()); idx = {}; nv = n
    for i in range(n):
        for j in range(i + 1, n): idx[i, j] = nv; nv += 1
    L = nv if d is not None else None; nv += 1 if d is not None else 0
    c = np.zeros(nv)
    if d is None: c[:n] = 1 if w is None else w
    else: c[L] = 1
    rows, lo, hi = [], [], []
    for j in range(n): rows.append({j: 1}); lo.append(p[j]); hi.append(INF)
    for (i, j), y in idx.items():
        rows.append({j: 1, i: -1, y: -H}); lo.append(p[j] - H); hi.append(INF)
        rows.append({i: 1, j: -1, y: H}); lo.append(p[i]); hi.append(INF)
    if d is not None:
        for j in range(n): rows.append({L: 1, j: -1}); lo.append(-d[j]); hi.append(INF)
    integ = np.zeros(nv); integ[n:n + len(idx)] = 1
    lb = np.zeros(nv); ub = np.r_[np.full(n, H), np.ones(len(idx)), [INF] if d is not None else []]
    if d is not None: lb[L] = -INF
    return _solve(c, rows, lo, hi, integ, lb, ub, tl)


def _completions(p, sol):
    return dict(zip(sol, np.cumsum(p[list(sol)])))


class T1:  # 1||sum C
    sol_type = 'perm'
    def gen(self, n, rng): return _wrap(dict(p=rng.integers(1, 30, n)), rng, 'perm', n, fam='T1')
    def cost(self, I, s):
        p = I['_c']['p']; return float(sum(_completions(p, s).values())) if _perm_ok(s, len(p)) else INF
    def milp(self, I, tl): return _disj(I['_c']['p'], tl)


class T2:  # 1||sum wC
    sol_type = 'perm'
    def gen(self, n, rng): return _wrap(dict(p=rng.integers(1, 30, n), w=rng.integers(1, 30, n)), rng, 'perm', n, fam='T2')
    def cost(self, I, s):
        c = I['_c']
        if not _perm_ok(s, len(c['p'])): return INF
        C = _completions(c['p'], s); return float(sum(c['w'][j] * C[j] for j in C))
    def milp(self, I, tl): return _disj(I['_c']['p'], tl, w=I['_c']['w'])


class T3:  # 1||Lmax
    sol_type = 'perm'
    def gen(self, n, rng):
        p = rng.integers(1, 30, n); return _wrap(dict(p=p, d=rng.integers(1, int(p.sum()) + 1, n)), rng, 'perm', n, fam='T3')
    def cost(self, I, s):
        c = I['_c']
        if not _perm_ok(s, len(c['p'])): return INF
        C = _completions(c['p'], s); return float(max(C[j] - c['d'][j] for j in C))
    def milp(self, I, tl): return _disj(I['_c']['p'], tl, d=I['_c']['d'])


class T4:  # TSP whose metric is secretly a line; only the distance matrix is exposed
    sol_type = 'perm'
    def gen(self, n, rng):
        x = rng.integers(0, 1000, n); return _wrap(dict(D=np.abs(x[:, None] - x[None, :])), rng, 'perm', n, fam='T4')
    def cost(self, I, s):
        D = I['_c']['D']
        if not _perm_ok(s, len(D)): return INF
        return float(sum(D[s[k], s[(k + 1) % len(s)]] for k in range(len(s))))
    def milp(self, I, tl):
        D = I['_c']['D']; n = len(D); e = [(i, j) for i in range(n) for j in range(n) if i != j]; ix = {a: k for k, a in enumerate(e)}
        nv = len(e) + n; c = np.zeros(nv); c[:len(e)] = [D[i, j] for i, j in e]; rows, lo, hi = [], [], []
        for i in range(n):
            rows.append({ix[i, j]: 1 for j in range(n) if j != i}); lo.append(1); hi.append(1)
            rows.append({ix[j, i]: 1 for j in range(n) if j != i}); lo.append(1); hi.append(1)
        u = len(e)
        for i in range(1, n):
            for j in range(1, n):
                if i != j: rows.append({u + i: 1, u + j: -1, ix[i, j]: n}); lo.append(-INF); hi.append(n - 1)
        return _solve(c, rows, lo, hi, np.r_[np.ones(len(e)), np.zeros(n)], np.zeros(nv), np.r_[np.ones(len(e)), np.full(n, n)], tl)


class T5:  # interval scheduling: maximum number of pairwise disjoint intervals (cost = -count)
    sol_type = 'subset'
    def gen(self, n, rng):
        a = rng.integers(0, 100, n); return _wrap(dict(a=a, b=a + rng.integers(1, 30, n)), rng, 'subset', n, fam='T5')
    def cost(self, I, s):
        c = I['_c']; S = [j for j in range(len(s)) if s[j]]
        for x in S:
            for y in S:
                if x < y and c['a'][x] < c['b'][y] and c['a'][y] < c['b'][x]: return INF
        return -float(len(S))
    def milp(self, I, tl):
        c = I['_c']; n = len(c['a']); rows = []
        for x in range(n):
            for y in range(x + 1, n):
                if c['a'][x] < c['b'][y] and c['a'][y] < c['b'][x]: rows.append({x: 1, y: 1})
        if not rows: rows = [{0: 1}]
        return _solve(-np.ones(n), rows, [-INF] * len(rows), [1] * len(rows), np.ones(n), np.zeros(n), np.ones(n), tl)


class T6:  # P||sum C, m machines; solution = list of m job sequences
    sol_type = 'machines'
    def gen(self, n, rng): return _wrap(dict(p=rng.integers(1, 30, n)), rng, 'machines', n, m=3, fam='T6')
    def cost(self, I, s):
        p = I['_c']['p']
        if sorted(j for q in s for j in q) != list(range(len(p))) or len(s) != I['m']: return INF
        return float(sum(sum(_completions(p, q).values()) for q in s if q))
    def milp(self, I, tl):  # positional assignment: x[j,i,k] = job j is k-th from last on machine i (contributes k*p_j)
        p = I['_c']['p']; n = len(p); m = I['m']; ix = {}; c = []
        for j in range(n):
            for i in range(m):
                for k in range(1, n + 1): ix[j, i, k] = len(c); c.append(k * p[j])
        rows, lo, hi = [], [], []
        for j in range(n): rows.append({ix[j, i, k]: 1 for i in range(m) for k in range(1, n + 1)}); lo.append(1); hi.append(1)
        for i in range(m):
            for k in range(1, n + 1): rows.append({ix[j, i, k]: 1 for j in range(n)}); lo.append(-INF); hi.append(1)
        nv = len(c); return _solve(c, rows, lo, hi, np.ones(nv), np.zeros(nv), np.ones(nv), tl)


class T7:  # unit-time jobs, deadlines, maximise total weight of on-time jobs (cost = -weight); subset must be schedulable
    sol_type = 'subset'
    def gen(self, n, rng): return _wrap(dict(d=rng.integers(1, max(2, n // 2) + 1, n), w=rng.integers(1, 50, n)), rng, 'subset', n, fam='T7')
    def cost(self, I, s):
        c = I['_c']; S = sorted(c['d'][j] for j in range(len(s)) if s[j])
        if any(S[k] < k + 1 for k in range(len(S))): return INF
        return -float(sum(c['w'][j] for j in range(len(s)) if s[j]))
    def milp(self, I, tl):
        c = I['_c']; n = len(c['d']); rows, lo, hi = [], [], []
        for t in sorted(set(c['d'])): rows.append({j: 1 for j in range(n) if c['d'][j] <= t}); lo.append(-INF); hi.append(t)
        return _solve(-c['w'].astype(float), rows, lo, hi, np.ones(n), np.zeros(n), np.ones(n), tl)


FAMILIES = dict(T1=T1(), T2=T2(), T3=T3(), T4=T4(), T5=T5(), T6=T6(), T7=T7())
