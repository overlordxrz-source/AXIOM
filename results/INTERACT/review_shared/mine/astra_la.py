"""Reviewer's check of one case of each of Astra's families with actual linear algebra (exact rationals), then the
reviewer's own minimax (mm.make). Optimal plans = all least-size sets of readings whose span contains the question."""
import itertools, sys
from fractions import Fraction
sys.path.insert(0, '.')
from mm import make

def rank(rows):
    M = [[Fraction(x) for x in r] for r in rows]; r = 0
    if not M: return 0
    for c in range(len(M[0])):
        p = next((i for i in range(r, len(M)) if M[i][c] != 0), None)
        if p is None: continue
        M[r], M[p] = M[p], M[r]
        for i in range(len(M)):
            if i != r and M[i][c] != 0:
                fct = M[i][c] / M[r][c]; M[i] = [a - fct * b for a, b in zip(M[i], M[r])]
        r += 1
    return r
def optima(readings, q, maxsize=4):
    for s in range(1, maxsize + 1):
        P = [S for S in itertools.combinations(range(len(readings)), s) if rank([readings[i] for i in S] + [q]) == rank([readings[i] for i in S])]
        if P: return s, frozenset(P)
    return None, frozenset()

def tasks(opt):
    choose = lambda t: opt[t][1]; count = lambda t: frozenset([len(opt[t][1])]); lst = lambda t: frozenset([opt[t][1]])
    return choose, count, lst

# Family A: R_i = (i, 1, d_i), d_i in {1, i+1}, question x; entries = good flags
for L, K in ((5, (2, 5)), (5, (3, 4)), (6, (2, 4))):
    insts = [g for g in itertools.product((0, 1), repeat=L) if sum(g) in K]
    opt = {g: optima([(i + 1, 1, 1 if g[i] else i + 2) for i in range(L)], (1, 0, 0)) for g in insts}
    prices = {v[0] for v in opt.values()}
    ch, co, li = tasks(opt)
    res = [make(insts, T)[0] for T in ([ch], [co], [ch, co], [li])]
    a = min(K); gap = min(b - c for b, c in zip(K[1:], K))
    formula = (L - a + 1, L - gap + 1, max(L - a + 1, L - gap + 1), L if gap == 1 else L - 1)
    print(f"A  L={L} K={K}: prices {prices}; choose/count/both/list = {tuple(res)}; Astra's formulas {formula}", flush=True)

# Family B: unknowns (x, y, s, t, u), question x + y + s + 2t
for m, n in ((2, 1), (3, 2), (2, 3)):
    insts = [(h,) + c for h in range(1, m + 1) for c in itertools.product((0, 1), repeat=n)]
    def menu(t):
        h, c = t[0], t[1:]
        R = [(1, 1 if i == h else i + 1, 0, 0, 0) for i in range(1, m + 1)] + [(0, 0, 1, 0, 0), (0, 0, 0, 1, 0)]
        R += [(0, 0, 0, 2 * j, 1) for j in range(1, n + 1)] + [(0, 0, 1, 2 * j + 2 + c[j - 1], 1) for j in range(1, n + 1)]
        return R
    # entries as revealed: the y-coefficients of P_i and the t-coefficients of V_j
    E = [tuple(menu(t)[i][1] for i in range(m)) + tuple(menu(t)[m + 2 + n + j][3] for j in range(n)) for t in insts]
    opt = {E[k]: optima(menu(insts[k]), (1, 1, 1, 2, 0)) for k in range(len(insts))}
    prices = {v[0] for v in opt.values()}; ch, co, li = tasks(opt)
    supports = {tuple(tuple(int(x != 0) for x in r) for r in menu(t)) for t in insts}
    res = [make(E, T)[0] for T in ([ch], [co], [ch, co], [li])]
    print(f"B  m={m} n={n}: prices {prices}; distinct looks {len(supports)}; choose/count/both/list = {tuple(res)}; Astra (m-1, n, m-1+n, m-1+n) = {(m-1, n, m-1+n, m-1+n)}", flush=True)
