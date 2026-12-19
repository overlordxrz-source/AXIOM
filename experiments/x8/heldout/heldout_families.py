"""X8 held-out families H1-H6, written with the conventions of train_families.py (which is imported, not changed).
Each family: sol_type, gen(n, rng) -> instance; cost(inst, sol) (minimise; inf if infeasible); milp(inst, tl) ->
dict(obj, proven, nodes, s). Instances expose only inst['attrs'] (per-item vectors under random per-family names, in
random per-family order), inst['n'], inst['m'] (one global integer) and inst['sol_type']; inst['_c'] holds the
canonical arrays for scoring and must never be read by a solver arm.

sol_types used: 'perm' (a sequence of all n items), 'subset' (0/1 vector of length n), 'machines' (list of m lists
whose union is a partition of range(n)), and one new type:
  'fractions': a length-n vector of floats x_j in [0, 1] (the fraction of item j taken). Needed for H1 because a
               fractional knapsack solution is not a subset, permutation or machine assignment.
Conventions shared with the training families: intervals are half-open (x and y overlap iff a_x < b_y and a_y < b_x,
as in T5); a job is late iff C_j > d_j (strict), as implied by T3/T7.
Run with /opt/homebrew/bin/python3."""
import numpy as np
from train_families import _wrap, _solve, _perm_ok, _completions, INF


def _cap(w, rng):   # knapsack capacity: uniform between a quarter and three quarters of the total weight
    W = int(w.sum()); lo = max(1, W // 4); return int(rng.integers(lo, max(lo, 3 * W // 4) + 1))   # (lo guard: W = 1)


def _sub_ok(s, n):
    return len(s) == n and all(x in (0, 1) for x in s)


def _overlap(a, b, x, y):
    return a[x] < b[y] and a[y] < b[x]


def _int_obj(r, shift=0):
    """H2-H6 have integer data, so every feasible solution has an integer objective. HiGHS returns c.x of a point that
    satisfies the constraints only to ~1e-6 (times the big-M coefficients), e.g. 106.999999 for 107, which would make
    an exact optimum look 1e-6 worse than 'optimal'. Round to the nearest integer when within 0.01 (else leave raw):
    any value within 0.5 of an integer optimum rounds correctly; 0.01 leaves room for the error growing with the big-M
    coefficient (~ sum of p, i.e. linear in n) while a clearly non-integral value is still left visible."""
    if r['obj'] is not None:
        o = r['obj'] + shift; r['obj'] = float(round(o)) if abs(o - round(o)) < 0.01 else o
    return r


# ------------------------------------------------------------------------------------------------------------- H1
class H1:  # fractional knapsack: maximise value of (fractionally) taken items within capacity m (cost = -value)
    sol_type = 'fractions'
    def gen(self, n, rng):
        w = rng.integers(1, 30, n); v = rng.integers(1, 50, n)
        return _wrap(dict(v=v, w=w), rng, 'fractions', n, m=_cap(w, rng), fam='H1')
    def cost(self, I, s):
        c = I['_c']; n = len(c['w'])
        try: x = np.asarray(s, float)
        except (TypeError, ValueError): return INF
        if x.shape != (n,) or not np.all(np.isfinite(x)): return INF
        if np.any(x < -1e-9) or np.any(x > 1 + 1e-9): return INF
        if float(c['w'] @ x) > I['m'] + 1e-9 * max(1.0, I['m']): return INF
        return -float(c['v'] @ x)
    def milp(self, I, tl):  # a linear programme (no integer variables)
        c = I['_c']; n = len(c['w'])
        return _solve(-c['v'].astype(float), [{j: float(c['w'][j]) for j in range(n)}], [-INF], [I['m']],
                      np.zeros(n), np.zeros(n), np.ones(n), tl)


# ------------------------------------------------------------------------------------------------------------- H2
class H2:  # interval partitioning: put every interval in a room, no two overlapping in one room; minimise rooms used
    sol_type = 'machines'   # m = n rooms are available (always enough); cost = number of non-empty rooms
    def gen(self, n, rng):
        a = rng.integers(0, 100, n); return _wrap(dict(a=a, b=a + rng.integers(1, 30, n)), rng, 'machines', n, m=n, fam='H2')
    def cost(self, I, s):
        c = I['_c']; n = len(c['a'])
        if len(s) != I['m'] or sorted(j for q in s for j in q) != list(range(n)): return INF
        for q in s:
            for i in range(len(q)):
                for k in range(i + 1, len(q)):
                    if _overlap(c['a'], c['b'], q[i], q[k]): return INF
        return float(sum(1 for q in s if q))
    def milp(self, I, tl):  # x[j,r] = interval j in room r, y[r] = room r used (graph-colouring formulation)
        c = I['_c']; n = len(c['a']); R = I['m']; ix = {}
        for j in range(n):
            for r in range(R): ix[j, r] = len(ix)
        y0 = len(ix); nv = y0 + R; cc = np.zeros(nv); cc[y0:] = 1; rows, lo, hi = [], [], []
        for j in range(n): rows.append({ix[j, r]: 1 for r in range(R)}); lo.append(1); hi.append(1)
        for r in range(R):
            for j in range(n): rows.append({ix[j, r]: 1, y0 + r: -1}); lo.append(-INF); hi.append(0)
            for x in range(n):
                for y in range(x + 1, n):
                    if _overlap(c['a'], c['b'], x, y): rows.append({ix[x, r]: 1, ix[y, r]: 1, y0 + r: -1}); lo.append(-INF); hi.append(0)
        return _int_obj(_solve(cc, rows, lo, hi, np.ones(nv), np.zeros(nv), np.ones(nv), tl))


# ------------------------------------------------------------------------------------------------------------- H3
class H3:  # 1||sum U_j. Solution = the set of on-time jobs (as in T7); feasible iff, sequenced by due date, all meet
    sol_type = 'subset'   # their due dates. cost = number of late jobs = n - |on-time set|.
    def gen(self, n, rng):
        p = rng.integers(1, 30, n); return _wrap(dict(p=p, d=rng.integers(1, int(p.sum()) + 1, n)), rng, 'subset', n, fam='H3')
    def cost(self, I, s):
        c = I['_c']; n = len(c['p'])
        if not _sub_ok(s, n): return INF
        S = sorted((j for j in range(n) if s[j]), key=lambda j: c['d'][j]); t = 0
        for j in S:
            t += c['p'][j]
            if t > c['d'][j]: return INF
        return float(n - len(S))
    def milp(self, I, tl):  # z_j = 1 if on time; for every due date t: total p of on-time jobs due by t <= t
        c = I['_c']; n = len(c['p']); rows, lo, hi = [], [], []
        for t in sorted(set(c['d'].tolist())): rows.append({j: float(c['p'][j]) for j in range(n) if c['d'][j] <= t}); lo.append(-INF); hi.append(t)
        return _int_obj(_solve(-np.ones(n), rows, lo, hi, np.ones(n), np.zeros(n), np.ones(n), tl), shift=n)


def _disj_tard(p, d, tl, lateness=False):
    """Single machine, disjunctive big-M model (as T1-T3): C_j completion, y_ij = 1 if i before j, T_j >= C_j - d_j,
    T_j >= 0. Minimise sum T_j. lateness=True drops T_j >= 0 (a deliberately wrong model, for the negative control)."""
    n = len(p); H = int(p.sum()); idx = {}; nv = n
    for i in range(n):
        for j in range(i + 1, n): idx[i, j] = nv; nv += 1
    T0 = nv; nv += n; c = np.zeros(nv); c[T0:] = 1; rows, lo, hi = [], [], []
    for j in range(n): rows.append({j: 1}); lo.append(p[j]); hi.append(INF)
    for (i, j), y in idx.items():
        rows.append({j: 1, i: -1, y: -H}); lo.append(p[j] - H); hi.append(INF)
        rows.append({i: 1, j: -1, y: H}); lo.append(p[i]); hi.append(INF)
    for j in range(n): rows.append({T0 + j: 1, j: -1}); lo.append(-d[j]); hi.append(INF)
    integ = np.zeros(nv); integ[n:T0] = 1
    lb = np.zeros(nv); ub = np.r_[np.full(n, H), np.ones(len(idx)), np.full(n, INF)]
    if lateness: lb[T0:] = -INF
    return _solve(c, rows, lo, hi, integ, lb, ub, tl)


def _f2_disj(p1, p2, tl, link=True, shared=True):
    """Two-machine flow shop, disjunctive big-M model (as T1-T3). C1_j, C2_j completions; C2_j >= C1_j + p2_j
    (machine 1 before machine 2); minimise Cmax. shared=True: one order binary y_ij for both machines (permutation
    flow shop, matching sol_type 'perm'); shared=False: a separate order on each machine (the general F2 problem,
    used in check_heldout.py to confirm that permutation schedules lose nothing). link=False drops the
    machine-1-before-machine-2 rows (a deliberately wrong model, for the negative control)."""
    n = len(p1); H = int(p1.sum() + p2.sum()); nv = 2 * n; idx = {}
    for i in range(n):
        for j in range(i + 1, n):
            y = nv; nv += 1; idx[0, i, j] = y
            if shared: idx[1, i, j] = y
            else: idx[1, i, j] = nv; nv += 1
    L = nv; nv += 1; c = np.zeros(nv); c[L] = 1; rows, lo, hi = [], [], []; P = (p1, p2)
    for j in range(n):
        rows.append({j: 1}); lo.append(p1[j]); hi.append(INF)
        rows.append({n + j: 1}); lo.append(p2[j]); hi.append(INF)
        if link: rows.append({n + j: 1, j: -1}); lo.append(p2[j]); hi.append(INF)
        rows.append({L: 1, n + j: -1}); lo.append(0); hi.append(INF)
    for (k, i, j), y in idx.items():
        a, b, p = k * n + i, k * n + j, P[k]
        rows.append({b: 1, a: -1, y: -H}); lo.append(p[j] - H); hi.append(INF)
        rows.append({a: 1, b: -1, y: H}); lo.append(p[i]); hi.append(INF)
    integ = np.zeros(nv); integ[2 * n:L] = 1
    lb = np.zeros(nv); ub = np.r_[np.full(2 * n, H), np.ones(L - 2 * n), [INF]]
    return _solve(c, rows, lo, hi, integ, lb, ub, tl)


# ------------------------------------------------------------------------------------------------------------- H4
class H4:  # F2||Cmax: every job on machine 1 then machine 2; solution = the job sequence (used on both machines)
    sol_type = 'perm'
    def gen(self, n, rng): return _wrap(dict(p1=rng.integers(1, 30, n), p2=rng.integers(1, 30, n)), rng, 'perm', n, fam='H4')
    def cost(self, I, s):
        c = I['_c']
        if not _perm_ok(s, len(c['p1'])): return INF
        t1 = t2 = 0
        for j in s: t1 += c['p1'][j]; t2 = max(t2, t1) + c['p2'][j]
        return float(t2)
    def milp(self, I, tl): return _int_obj(_f2_disj(I['_c']['p1'], I['_c']['p2'], tl))


# ------------------------------------------------------------------------------------------------------------- H5
class H5:  # 1||sum T_j (NP-hard): total tardiness, T_j = max(0, C_j - d_j)
    sol_type = 'perm'
    def gen(self, n, rng):
        p = rng.integers(1, 30, n); return _wrap(dict(p=p, d=rng.integers(1, int(p.sum()) + 1, n)), rng, 'perm', n, fam='H5')
    def cost(self, I, s):
        c = I['_c']
        if not _perm_ok(s, len(c['p'])): return INF
        C = _completions(c['p'], s); return float(sum(max(0, C[j] - c['d'][j]) for j in C))
    def milp(self, I, tl): return _int_obj(_disj_tard(I['_c']['p'], I['_c']['d'], tl))


# ------------------------------------------------------------------------------------------------------------- H6
class H6:  # 0-1 knapsack: maximise value of a subset of weight <= m (cost = -value)
    sol_type = 'subset'
    def gen(self, n, rng):
        w = rng.integers(1, 30, n); v = rng.integers(1, 50, n)
        return _wrap(dict(v=v, w=w), rng, 'subset', n, m=_cap(w, rng), fam='H6')
    def cost(self, I, s):
        c = I['_c']; n = len(c['w'])
        if not _sub_ok(s, n): return INF
        if sum(c['w'][j] for j in range(n) if s[j]) > I['m']: return INF
        return -float(sum(c['v'][j] for j in range(n) if s[j]))
    def milp(self, I, tl):
        c = I['_c']; n = len(c['w'])
        return _int_obj(_solve(-c['v'].astype(float), [{j: float(c['w'][j]) for j in range(n)}], [-INF], [I['m']],
                               np.ones(n), np.zeros(n), np.ones(n), tl))


HELDOUT = dict(H1=H1(), H2=H2(), H3=H3(), H4=H4(), H5=H5(), H6=H6())
