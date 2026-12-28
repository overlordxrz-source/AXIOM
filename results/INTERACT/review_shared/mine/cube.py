"""Reviewer's subcube minimax for free bits (independent of shared_work.py). D of a multi-valued function on n free bits,
computed bottom-up over the 3^n subcubes. Usage: cube.py 3 (exhaustive 3-bit recount) | cube.py 4 (4-bit search)."""
import itertools, sys
n = int(sys.argv[1]); NP = 1 << n
cubes = list(itertools.product((0, 1, 2), repeat=n))
cubes.sort(key=lambda c: c.count(2)); idx = {c: k for k, c in enumerate(cubes)}
pt = [sum(b << (n - 1 - i) for i, b in enumerate(c)) if 2 not in c else -1 for c in cubes]
kids = []
for c in cubes:
    ks = []
    for i in range(n):
        if c[i] == 2: ks.append((idx[c[:i] + (0,) + c[i + 1:]], idx[c[:i] + (1,) + c[i + 1:]]))
    kids.append(ks)
FULL = len(cubes) - 1
def Dtab(vals):  # vals: list over the 2^n points; returns list D over cubes
    mask = [0] * len(cubes); D = [0] * len(cubes)
    for k in range(len(cubes)):
        if pt[k] >= 0: mask[k] = 1 << vals[pt[k]]; continue
        a, b = kids[k][0]; mask[k] = mask[a] | mask[b]
        if mask[k] & (mask[k] - 1) == 0: continue
        D[k] = min(1 + max(D[a], D[b]) for a, b in kids[k])
    return D
def val(f, p): return f >> p & 1
def rel(f): return frozenset(v for v in range(n) if any(val(f, p) != val(f, p ^ (1 << (n - 1 - v))) for p in range(NP)))
def Dset(fs): return Dtab([sum(val(f, p) << j for j, f in enumerate(fs)) for p in range(NP)])[FULL]

if n == 3:
    fs = range(256); D1 = {f: Dset([f]) for f in fs}; R = {f: rel(f) for f in fs}
    J = {(f, g): Dset([f, g]) for f in fs for g in fs}
    shared = [(f, g) for f in fs for g in fs if R[f] & R[g]]
    nosave = [p for p in shared if J[p] == D1[p[0]] + D1[p[1]]]
    disj_bad = sum(J[(f, g)] != D1[f] + D1[g] for f in fs for g in fs if not R[f] & R[g])
    print("3 bits: ordered pairs", len(J), "| disjoint", 65536 - len(shared), "of which not the sum", disj_bad, "| sharing a bit", len(shared), "| of these no saving", len(nosave), flush=True)
    groups = {}
    for (f, g), j in J.items(): groups.setdefault((D1[f], D1[g], R[f], R[g]), set()).add(j)
    var = [k for k, v in groups.items() if len(v) > 1]
    ext = [k for k in var if min(groups[k]) == max(k[0], k[1]) and max(groups[k]) == k[0] + k[1] and k[0] + k[1] > max(k[0], k[1])]
    print("26c groups", len(groups), "| with varying joint cost", len(var), "| groups containing both the max and the sum:", len(ext), "e.g.", [(k[0], k[1], sorted(k[2]), sorted(k[3]), sorted(groups[k])) for k in ext[:3]], flush=True)
    # restriction identity: J(S) = D_g(S) where f is settled, else min_x 1 + max over halves; computed from per-function tables
    bad = 0
    for f in fs:
        Tf = Dtab([val(f, p) for p in range(NP)])
        for g in fs:
            Tg = Dtab([val(g, p) for p in range(NP)]); F = [0] * len(cubes)
            for k in range(len(cubes)):
                if Tf[k] == 0: F[k] = Tg[k]
                else: F[k] = min(1 + max(F[a], F[b]) for a, b in kids[k])
            bad += F[FULL] != J[(f, g)]
    print("identity D(f,g) = min over f-trees of max over leaves (depth + D(g | leaf)): exceptions in 65,536 pairs:", bad, flush=True)
    nc = [f for f in fs if D1[f] > 0]
    tri = hid = 0
    for f, g, h in itertools.combinations(nc, 3):
        if J[(f, g)] == D1[f] + D1[g] and J[(f, h)] == D1[f] + D1[h] and J[(g, h)] == D1[g] + D1[h]:
            tri += 1; hid += Dset([f, g, h]) < D1[f] + D1[g] + D1[h]
    print("28d non-constant triples with every pair at its sum:", tri, "| of these saving together:", hid, flush=True)
    print("28d check, same bound: hidden saving never exceeds the cheapest:", flush=True)
else:
    D1 = {}; R = {}
    for f in range(1 << NP):
        D1[f] = Dset([f]); R[f] = rel(f)
    from collections import Counter
    print("4 bits: functions by D:", sorted(Counter(D1.values()).items()), flush=True)
    lits = [f for f in D1 if D1[f] == 1]; d2 = [f for f in D1 if D1[f] == 2]; d3all = [f for f in D1 if D1[f] == 3 and len(R[f]) == 4]
    print("literals", len(lits), "| D = 2:", len(d2), "| D = 3 depending on all 4:", len(d3all), flush=True)
    cand = [(f, g) for f in lits for g in d2 if R[f] & R[g]] + [(f, g) for f in lits for g in d3all] + [(f, g) for f in d2 for g in d2 if R[f] & R[g] and len(R[f] | R[g]) == 4]
    found = Counter(); ex = {}
    for f, g in cand:
        if Dset([f, g]) == D1[f] + D1[g]:
            key = (D1[f], D1[g], len(R[f] | R[g])); found[key] += 1; ex.setdefault(key, (f, g))
    print("candidates (all pairs that can lack a saving while sharing a bit, with D >= 1):", len(cand), "| no saving, by (D(f), D(g), |union of relevant bits|):", dict(found), "| examples (truth tables):", ex, flush=True)
