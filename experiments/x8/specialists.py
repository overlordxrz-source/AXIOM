"""X8 specialist baselines (written before the DSL freeze; uses only training knowledge).
S-train: textbook rules for T1-T7, generic over 'role bindings' (which exposed attribute plays which role), recognised
by try-and-verify. Each candidate = (rule, binding). Costs counted: candidates tried, rule executions."""
import itertools, numpy as np
INF = float('inf')


def _vecs(I): return [k for k, v in I['attrs'].items() if np.ndim(v) == 1]
def _mats(I): return [k for k, v in I['attrs'].items() if np.ndim(v) == 2]


def r_sort(I, a, desc):              # SPT / EDD / LPT etc.: order by one attribute
    v = I['attrs'][a]; o = np.argsort(-v if desc else v, kind='stable'); return [int(x) for x in o]
def r_ratio(I, a, b, desc):          # WSPT-type: order by a/b
    v = I['attrs'][a] / np.maximum(I['attrs'][b], 1e-12); o = np.argsort(-v if desc else v, kind='stable'); return [int(x) for x in o]
def r_line(I, D):                    # hidden line metric: start at an extreme item, sort by distance from it
    M = I['attrs'][D]; e = int(np.argmax(M[0])); return [int(x) for x in np.argsort(M[e], kind='stable')]
def r_interval(I, a, b):             # earliest-finish greedy
    A, B = I['attrs'][a], I['attrs'][b]; s = [0] * I['n']; last = -INF
    for j in np.argsort(B, kind='stable'):
        if A[j] >= last: s[int(j)] = 1; last = B[j]
    return s
def r_rr(I, a):                      # SPT then round robin over machines
    o = np.argsort(I['attrs'][a], kind='stable'); m = I['m']; q = [[] for _ in range(m)]
    for k, j in enumerate(o): q[k % m].append(int(j))
    return q
def r_greedy_add(I, a, desc, cost):  # matroid-type greedy: add items by key if the solution stays feasible and improves
    v = I['attrs'][a]; s = [0] * I['n']; cur = cost(I, s)
    for j in np.argsort(-v if desc else v, kind='stable'):
        s[int(j)] = 1; c = cost(I, s)
        if c <= cur and c < INF: cur = c
        else: s[int(j)] = 0
    return s


def candidates(I, cost):
    st = I['sol_type']; V = _vecs(I); M = _mats(I); out = []
    if st == 'perm':
        out += [('sort', a, d) for a in V for d in (0, 1)]
        out += [('ratio', a, b, d) for a in V for b in V if a != b for d in (0, 1)]
        out += [('line', D) for D in M]
    elif st == 'subset':
        out += [('interval', a, b) for a in V for b in V if a != b]
        out += [('greedy_add', a, d) for a in V for d in (0, 1)]
    elif st == 'machines':
        out += [('rr', a) for a in V]
    return out


def run(c, I, cost):
    k = c[0]
    if k == 'sort': return r_sort(I, c[1], c[2])
    if k == 'ratio': return r_ratio(I, c[1], c[2], c[3])
    if k == 'line': return r_line(I, c[1])
    if k == 'interval': return r_interval(I, c[1], c[2])
    if k == 'rr': return r_rr(I, c[1])
    if k == 'greedy_add': return r_greedy_add(I, c[1], c[2], cost)
    raise ValueError(k)


def recognise(F, val, opt, tol=0.0):
    """Try-and-verify over S-train candidates on validation instances `val` with proven optima `opt`.
    Returns (accepted candidate or None, tries, executions)."""
    tries = execs = 0
    for c in candidates(val[0], F.cost):
        tries += 1; ok = True
        for I, o in zip(val, opt):
            execs += 1; s = run(c, I, F.cost); v = F.cost(I, s)
            if not (v <= o + tol * abs(o) + 1e-9): ok = False; break
        if ok: return c, tries, execs
    return None, tries, execs
