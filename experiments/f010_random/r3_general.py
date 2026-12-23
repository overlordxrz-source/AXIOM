"""R3. (a) K = 1, exact by the step-list theorem, models I and II; (b) random SETS chosen in advance, n <= 5; (c) adaptive random readers for (3,2) and (4,2), prices restricted to a grid: a LOWER bound that rises with the grid.
Usage: r3_general.py a|b|c . Forecasts are in RANDOM_READS.md section 4 (stamped)."""
import sys, itertools, numpy as np; from scipy.optimize import linprog; from scipy.sparse import coo_matrix
part = sys.argv[1]; out = []; say = lambda s: (out.append(s), print(s, flush=True))
Lm = lambda n: [2. ** -(i + 1) for i in range(1, n + 1)]
def Ustar(m): return (1 - 2. ** -m) / 8
def Astar(n, K): return 1 / (2 ** K / Ustar(n - K) + 16 * sum(2 ** (k - 1) for k in range(K - 1, 0, -2)))
class LP:
    def __init__(s): s.n = 0; s.A = [[], [], [], []]; s.E = [[], [], [], []]; s.ra = s.re = 0
    def var(s, k=1): s.n += k; return s.n - k
    def add(s, M, cols, vals, b):
        r = s.ra if M is s.A else s.re; M[0] += [r] * len(cols); M[1] += cols; M[2] += vals; M[3].append(b)
        if M is s.A: s.ra += 1
        else: s.re += 1
    def solve(s, z):
        c = np.zeros(s.n); c[z] = 1; f = lambda M, r: coo_matrix((M[2], (M[0], M[1])), shape=(r, s.n)).tocsr()
        o = linprog(c, A_ub=f(s.A, s.ra), b_ub=s.A[3], A_eq=f(s.E, s.re), b_eq=s.E[3], bounds=(0, None), method='highs'); assert o.status == 0, o.message; return o.fun, o.x
def cost(L, a, t, j): return sum(l * (max(x - t, 0) if i < j else max(t - x, 0)) for i, (l, x) in enumerate(zip(L, a)))
def sets(n, K, ts, model, L=None):
    L = L or Lm(n); lp = LP(); z = lp.var(); Ss = list(itertools.combinations(range(n), K)); P = [lp.var() for _ in Ss]; lp.add(lp.E, P, [1.] * len(P), 1.); steps = [(0.,) * q + (1.,) * (n - q) for q in range(n + 1)]; m = {}
    for s, S in enumerate(Ss):
        for q in range(n + 1):
            ob = tuple(steps[q][i] for i in S)
            for k in range(len(ts)):
                if (s, ob, k) not in m: v = lp.var(n + 1); m[s, ob, k] = v; lp.add(lp.E, list(range(v, v + n + 1)) + [P[s]], [1.] * (n + 1) + [-1.], 0.)
    for q, a in enumerate(steps):
        c = [[cost(L, a, t, j) for j in range(n + 1)] for t in ts]; ob = [tuple(a[i] for i in S) for S in Ss]
        if model == 1:
            for k in range(len(ts)): lp.add(lp.A, [m[s, ob[s], k] + j for s in range(len(Ss)) for j in range(n + 1)] + [z], c[k] * len(Ss) + [-1.], 0.)
        else:
            sv = [lp.var() for _ in Ss]
            for s in range(len(Ss)):
                for k in range(len(ts)): lp.add(lp.A, [m[s, ob[s], k] + j for j in range(n + 1)] + [sv[s]], c[k] + [-1.], 0.)
            lp.add(lp.A, sv + [z], [1.] * len(Ss) + [-1.], 0.)
    f, x = lp.solve(z); return f, [round(x[p], 3) for p in P]
def adaptive(n, K, pr, ts):
    L = Lm(n); lp = LP(); z = lp.var(); lists = list(itertools.combinations_with_replacement(pr, n)); W = {}; leaf = {}; rows = {}
    def grow(hist, parent, ls):   # hist = ((pos, value), ...) in reading order
        if len(hist) == K: leaf[hist] = (parent, ls); return
        done = {i for i, _ in hist}; vs = {i: lp.var() for i in range(n) if i not in done}
        if parent is None: lp.add(lp.E, list(vs.values()), [1.] * len(vs), 1.)
        else: lp.add(lp.E, list(vs.values()) + [parent], [1.] * len(vs) + [-1.], 0.)
        for i, v in vs.items():
            by = {}
            for l in ls: by.setdefault(lists[l][i], []).append(l)
            for x, l2 in by.items(): grow(hist + ((i, x),), v, l2)
    grow((), None, range(len(lists))); C = {(l, k): [cost(L, lists[l], t, j) for j in range(n + 1)] for l in range(len(lists)) for k, t in enumerate(ts)}
    for h, (p, ls) in leaf.items():
        for k in range(len(ts)):
            v = lp.var(n + 1); lp.add(lp.E, list(range(v, v + n + 1)) + [p], [1.] * (n + 1) + [-1.], 0.)
            for l in ls: r = rows.setdefault((l, k), ([], [])); r[0].extend(range(v, v + n + 1)); r[1].extend(C[l, k])
    for r in rows.values(): lp.add(lp.A, r[0] + [z], r[1] + [-1.], 0.)
    return lp.solve(z)[0]
if part == 'a':
    ts = np.linspace(0, 1, 42)[1:-1].tolist() + [.5]
    for n in range(2, 9):
        (f1, p1), (f2, p2) = sets(n, 1, ts, 1), sets(n, 1, ts, 2); A = Astar(n, 1); say(f'n={n}, one read: fixed threshold {f1:.6f} ({f1 / A:.4f} of A*), threshold after the read {f2:.6f} ({f2 / A:.4f}), A* {A:.6f}; reads position 1, 2, ... with prob. {p1[:4]}')
if part == 'b':
    ts = np.linspace(0, 1, 22)[1:-1].tolist() + [.5]
    for n in range(3, 6):
        for K in range(2, n): (f1, p1), (f2, p2) = sets(n, K, ts, 1), sets(n, K, ts, 2); A = Astar(n, K); say(f'n={n}, K={K}, sets drawn in advance: fixed threshold {f1 / A:.4f} of A*, after the read {f2 / A:.4f} of A*')
if part == 'c':
    ts = [.1, .2, .3, .4, .5, .6, .7, .8, .9]
    for n, K, gs in ((3, 2, (1, 2, 3, 4, 5, 6, 8, 10)), (4, 2, (1, 2, 3, 4, 5))):
        for g in gs: f = adaptive(n, K, [i / g for i in range(g + 1)], ts); say(f'n={n}, K={K}, adaptive random reader, {g + 1} price levels: at least {f:.6f} = {f / Astar(n, K):.4f} of A*')
open(f'results/F010_RANDOM/r3{part}.txt', 'w').write('\n'.join(out) + '\n')
