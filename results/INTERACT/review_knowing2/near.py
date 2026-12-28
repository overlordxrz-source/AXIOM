"""near.py SECONDS SEED [NAMES]: as climb.py, but start from real vectors that satisfy as many of the matroid's dependencies as possible (the rest is broken),
because such weightings are nearly free of leaks. CONTROL: for Pappus (real vectors exist) the search must reach 'no leak at all' (99)."""
from climb import *
def solve(A, b):
    """one solution x of sum x_j A_j = b (A list of column vectors), and nullspace dimension; None if none"""
    k = len(A); d = len(b); R = [[A[j][i] for j in range(k)] + [b[i]] for i in range(d)]; piv = []; row = 0
    for c in range(k):
        p = next((i for i in range(row, d) if R[i][c] != 0), None)
        if p is None: continue
        R[row], R[p] = R[p], R[row]; f = R[row][c]; R[row] = [x / f for x in R[row]]
        for i in range(d):
            if i != row and R[i][c] != 0: g = R[i][c]; R[i] = [x - g * y for x, y in zip(R[i], R[row])]
        piv.append(c); row += 1
    if any(R[i][k] != 0 for i in range(row, d)): return None
    x = [Fr(0)] * k
    for i, c in enumerate(piv): x[c] = R[i][k]
    return x, k - row
def null(A, k):
    """basis of all x with A x = 0; A = rows"""
    R = [r[:] for r in A]; piv = []; row = 0
    for c in range(k):
        p = next((i for i in range(row, len(R)) if R[i][c] != 0), None)
        if p is None: continue
        R[row], R[p] = R[p], R[row]; f = R[row][c]; R[row] = [x / f for x in R[row]]
        for i in range(len(R)):
            if i != row and R[i][c] != 0: g = R[i][c]; R[i] = [x - g * y for x, y in zip(R[i], R[row])]
        piv.append(c); row += 1
    out = []
    for f in range(k):
        if f not in piv: x = [Fr(0)] * k; x[f] = Fr(1); [x.__setitem__(c, -R[i][f]) for i, c in enumerate(piv)]; out.append(x)
    return out
def almost(C, n, rk, r):
    """vectors placed one after the other; each obeys a random largest choice of the dependencies among the earlier ones"""
    order = r.sample(range(n), n); V = {}
    for e in order:
        cons = [c for c in C if n1(c) <= rk and c >> e & 1 and all(x in V for x in range(n) if x != e and c >> x & 1)]; r.shuffle(cons); eqs = []
        for c in cons:
            N = null([V[x] for x in range(n) if x != e and c >> x & 1], rk)          # functionals vanishing on the span
            sp = null(eqs + N, rk)
            if sp and not any(solve([V[x]], s)  for s in (sp if len(sp) == 1 else []) for x in V): eqs = eqs + N
        sp = null(eqs, rk) if eqs else [[Fr(int(i == j)) for j in range(rk)] for i in range(rk)]
        V[e] = [sum(c * s[j] for c, s in zip(cs, sp)) for cs in [[Fr(r.choice((1, 1, -1, 2, 3, -2, 5))) for _ in sp]] for j in range(rk)]
    return V
def start(F, C0, n, rk, q, du, M, r):
    V = almost(C0, n, rk, r); m = n - 1; rest = [x for x in range(n) if x != q]
    if du: N = null([[V[e][i] for e in range(n)] for i in range(rk)], n); V = {e: [x[e] for x in N] for e in range(n)}
    W = {}; bad = []
    for k in F:
        el = [i for i in range(m) if k >> i & 1]; s = solve([V[rest[i]] for i in el], V[q])
        if s and s[1] == 0 and all(s[0]): W[k] = [Fr(0)] * m; [W[k].__setitem__(i, c) for i, c in zip(el, s[0])]
        else: bad.append(k)
    for k in bad: W[k] = new(W, k, F, M, m, r)
    return W, len(bad)
def climb2(F, D, C0, n, rk, q, du, r, end, stats):
    m = n - 1; Ls = outside(F, m); M = modular(F, D, n, q); best = (0, 0); fewest = 99; keep = None
    while time.time() < end:
        W, b = start(F, C0, n, rk, q, du, M, r); fewest = min(fewest, b)
        if b > max(3, len(F) // 2): continue
        sc = lambda: (lambda t, c: (t, -c))(*leak([W[k] for k in F], m, Ls)); s = sc(); stats[s[0]] = stats.get(s[0], 0) + 1; idle = 0
        while idle < 3 * len(F) and time.time() < end and s[0] < 99:
            k = r.choice(F); old = W[k]; W[k] = new({j: w for j, w in W.items() if j != k}, k, F, M, m, r); s2 = sc(); stats[s2[0]] = stats.get(s2[0], 0) + 1
            if s2 > s: s = s2; idle = 0
            elif s2 == s: idle += 1
            else: W[k] = old; idle += 1
        if s > best: best = s; keep = {k: list(w) for k, w in W.items()}
    return best, keep, fewest, max(m - n1(L) for L in Ls)
RK = {"Fano": 3, "Fano+free point": 3, "MacLane": 3, "nonPappus": 3, "AG(2,3)": 3, "CONTROL Pappus (has real vectors)": 3}
if __name__ == "__main__":
    sec, seed = float(sys.argv[1]), int(sys.argv[2]); only = sys.argv[3:]; r = random.Random(seed)
    for name, (n, C) in MAT.items():
        if only and not any(o in name for o in only): continue
        for du in (0, 1):
            D = dual(C, n) if du else C; seen = set()
            for q in range(n):
                F = port(D, q); m = n - 1; key = (len(F), tuple(sorted(map(n1, F))), tuple(sorted(sum(f >> i & 1 for f in F) for i in range(m))))
                if key in seen: continue
                seen.add(key); st = {}; b, W, few, cmax = climb2(F, D, C, n, RK.get(name, 4), q, du, r, time.time() + sec, st)
                print(f"{name}{' DUAL' if du else ''} q={q}: {len(F)} smallest sets, trivial bound {cmax + 1}, fewest w not from vectors {few}; dearest cheapest leak {b[0]} ({-b[1]}); weightings by cheapest leak {dict(sorted(st.items()))}", flush=True)
