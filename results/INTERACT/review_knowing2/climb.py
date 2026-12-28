"""climb.py SECONDS SEED: make the cheapest leak as dear as possible, for ports of matroids WITHOUT real vectors.
Start weights: random, or 'propagated' (each new w_K forced by two known ones wherever step 3(i) of the proof forces it), then change one w_K at a time and keep what is not worse.
Score = (cheapest leak t, - number of leaks of that size). The proof says t <= 4 always."""
import sys, time
from lib import *
def modular(F, C, n, q):
    """K -> pairs (K1,K2) with K inside K1+K2, all three circuits through q in one set of nullity 2; with the part K misses"""
    nul = nullity_table(C, n); up = lambda k: (k & ((1 << q) - 1)) | (k >> q << (q + 1)); out = {k: [] for k in F}
    for a, b in itertools.combinations(F, 2):
        if nul[up(a | b) | 1 << q] != 2: continue
        for k in F:
            if k != a and k != b and k & (a | b) == k: out[k].append((a, b, (a | b) & ~k))
    return out
def forced(W, k, tr, m, r):
    a, b, miss = tr; i = r.choice([i for i in range(m) if miss >> i & 1]); x, y = W[a][i], W[b][i]
    if x == y: return None
    t = Fr(y) / (y - x); v = [t * p + (1 - t) * s if k >> i & 1 else Fr(0) for i, (p, s) in enumerate(zip(W[a], W[b]))]
    return v if all(v[i] != 0 for i in range(m) if k >> i & 1) and max(abs(z.numerator) + z.denominator for z in v) < 10**6 else None
def fresh(W, k, F, m, r):
    """equal weights where a leak at 2 would come otherwise, else small random"""
    v = [Fr(0)] * m
    for i in range(m):
        if k >> i & 1:
            eq = [W[j][i] for j in W if j != k and j >> i & 1 and not any(s & ((j | k) & ~(1 << i)) == s for s in F)]
            v[i] = r.choice(eq) if eq else Fr(r.choice((1, 1, 1, -1, 2, -2, 3, 4)), r.choice((1, 1, 2, 3)))
    return v
def new(W, k, F, M, m, r):
    c = [t for t in M[k] if t[0] in W and t[1] in W]; r.shuffle(c)
    for t in c[:4]:
        v = forced(W, k, t, m, r)
        if v: return v
    return fresh(W, k, F, m, r)
def climb(F, C, n, q, r, end, stats):
    m = n - 1; Ls = outside(F, m); M = modular(F, C, n, q); best = (0, 0)
    while time.time() < end:
        W = {}; mode = r.random()
        for k in r.sample(F, len(F)): W[k] = new(W, k, F, M, m, r) if mode < .85 else [Fr(r.choice((1, -1, 2, 3))) if k >> i & 1 else Fr(0) for i in range(m)]
        sc = lambda: (lambda t, c: (t, -c))(*leak([W[k] for k in F], m, Ls)); s = sc(); stats[s[0]] = stats.get(s[0], 0) + 1; idle = 0
        while idle < 3 * len(F) and time.time() < end:
            k = r.choice(F); old = W[k]; W[k] = new({j: w for j, w in W.items() if j != k}, k, F, M, m, r); s2 = sc(); stats[s2[0]] = stats.get(s2[0], 0) + 1
            if s2 > s: s = s2; idle = 0
            elif s2 == s: idle += 1
            else: W[k] = old; idle += 1
        if s > best: best = s; keep = {k: list(w) for k, w in W.items()}
    return best, keep, max(m - n1(L) for L in Ls)
MAT = {"Fano": (7, rank3(7, FANO)), "Fano+free point": (8, rank3(8, FANO)), "MacLane": (8, rank3(8, MACLANE)), "Vamos": (8, rank4(8, VAMOS)), "F8": (8, rank4(8, F8)), "AG(3,2)": (8, rank4(8, AG32)), "nonPappus": (9, rank3(9, NONPAPPUS)), "AG(2,3)": (9, rank3(9, AG)), "CONTROL Pappus (has real vectors)": (9, rank3(9, PAPPUS))}
if __name__ == "__main__":
    sec, seed = float(sys.argv[1]), int(sys.argv[2]); only = sys.argv[3:]; r = random.Random(seed)
    for name, (n, C) in MAT.items():
        if only and not any(o in name for o in only): continue
        for du in (0, 1):
            D = dual(C, n) if du else C; seen = set()
            for q in range(n):
                F = port(D, q); m = n - 1; key = (len(F), tuple(sorted(map(n1, F))), tuple(sorted(sum(f >> i & 1 for f in F) for i in range(m))))
                if key in seen: continue
                seen.add(key); st = {}; b, W, cmax = climb(F, D, n, q, r, time.time() + sec, st)
                print(f"{name}{' DUAL' if du else ''} q={q}: {len(F)} smallest sets, trivial bound {cmax + 1}; dearest cheapest leak found {b[0]} ({-b[1]} of them); weightings by cheapest leak {dict(sorted(st.items()))}", flush=True)
