"""1 Seymour's list against the circuit rules, all patterns on 4 and 5 facts; cheapest leak for all patterns that are no port (step 2: 3 is enough)
2 the two existence facts that steps 3(ii),(iii) need and do not state; 3 negative control: a leak of 7 when a smallest set is not cheap"""
import random, time
from lib import *
r = random.Random(5); t0 = time.time()
def antichains(m):
    out = {frozenset()}
    for s in range(1, 1 << m): out |= {A | {s} for A in out if all(s & t != s and s & t != t for t in A)}
    return [sorted(A) for A in out if A]
def isport(F, m):
    q = 1 << m; D = []
    for a, b in itertools.combinations(F, 2):
        u = a | b; c = u
        for s in F:
            if s & u == s: c &= s
        if u & ~c: D.append(u & ~c)
    C = [q | a for a in F] + minimal(D)
    return not any(a != b and a & b == a for a in C for b in C) and all(any(c & ~((a | b) & ~(1 << i)) == 0 for c in C) for a, b in itertools.combinations(C, 2) for i in range(m + 1) if a >> i & 1 and b >> i & 1)
def canon(F, k): return min(tuple(sorted(sum(1 << p[i] for i in range(k) if s >> i & 1) for s in F)) for p in itertools.permutations(range(k)))
b = lambda *x: sum(1 << (i - 1) for i in x)
FORB = {4: {canon(F, 4) for F in ([b(1,2),b(2,3),b(3,4)], [b(1,2),b(2,3),b(2,4),b(3,4)], [b(2,3),b(2,4),b(1,3,4)], [b(1,2,3),b(1,4),b(2,4),b(3,4)])}, 5: {canon([b(1,2,3,4)] + [b(i,5) for i in (1,2,3,4)], 5)}}
def hasforb(F, m):
    for k in (4, 5):
        if k > m: continue
        for keep in itertools.combinations(range(m), k):
            rest = [i for i in range(m) if i not in keep]
            for X in range(1 << len(rest)):
                x = sum(1 << rest[j] for j in range(len(rest)) if X >> j & 1); y = sum(1 << i for i in rest) & ~x
                G = minimal([s & ~x for s in F if not s & y])
                if len(G) < 3 or 0 in G: continue
                if canon([sum(1 << j for j, i in enumerate(keep) if s >> i & 1) for s in G], k) in FORB[k]: return True
    return False
for m in (4, 5):
    A = antichains(m); A = A if m == 4 else A; same = ports = 0; hist = {}
    for F in A:
        p = isport(F, m); ports += p
        if m == 4 or r.random() < .35: same += (p == (not hasforb(F, m))); hist["compared"] = hist.get("compared", 0) + 1
        if not p:
            Ls = outside(F, m); best = 0
            for _ in range(12):
                W = {}
                for k in r.sample(F, len(F)):
                    v = [0] * m
                    for i in range(m):
                        if k >> i & 1:
                            eq = [W[j][i] for j in W if j >> i & 1 and not any(s & ((j | k) & ~(1 << i)) == s for s in F)]; v[i] = r.choice(eq) if eq else r.choice((1, 1, 1, -1, 2, 3))
                    W[k] = v
                best = max(best, leak(list(W.values()), m, Ls)[0])
            hist[best] = hist.get(best, 0) + 1
    print(f"{m} facts: {len(A)} patterns, {ports} ports; list agrees with circuit rules {same} of {hist.pop('compared')}; no port, dearest cheapest leak over 12 weightings: {hist}  {time.time() - t0:.0f} s", flush=True)
def conn(C, T):
    c = [x for x in C if x & T == x]
    if not c: return False
    g = c[0]; ch = True
    while ch:
        ch = False
        for x in c:
            if x & g and x & ~g: g |= x; ch = True
    return g == T
MATS = {"Fano": (7, rank3(7, FANO)), "MacLane": (8, rank3(8, MACLANE)), "Vamos": (8, rank4(8, VAMOS)), "F8": (8, rank4(8, F8)), "nonPappus": (9, rank3(9, NONPAPPUS))}
for name, (n, C0) in MATS.items():
    for C in (C0, dual(C0, n)):
        nul = nullity_table(C, n); un = [T for T in range(1, 1 << n) if nul[T] in (2, 3) and conn(C, T)]; T2 = [T for T in un if nul[T] == 2]; T3 = [T for T in un if nul[T] == 3]
        a = all(any(T & (D | 1 << q) == D | 1 << q for T in T2) for q in range(n) for D in C if not D >> q & 1); c = all(any(T & (S | 1 << q) == S | 1 << q for T in T3) for q in range(n) for S in T2 if not S >> q & 1)
        print(name, "T exists for every circuit without q:", a, "| T' exists for every T without q:", c)
m = 8; path = [[int(j in (i, i + 1)) for j in range(m)] for i in range(m - 1)]; F = [1 << i | 1 << j for i in range(m) for j in range(i + 1, m, 2) if (i, j) != (0, 7)]
print("control, only 7 of the 15 smallest sets cheap (path of 8 facts, 1-8 left out of the pattern): cheapest leak", leak(path, m, outside(F, m))[0])
