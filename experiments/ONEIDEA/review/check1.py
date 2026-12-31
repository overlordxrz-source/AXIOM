import random, time, itertools
from collections import Counter
from own import *
def full(p):
    W = p.ways(p.top); return len(W), len({p.Q(T) for T in W}), len(p.groups(W, False)), len(p.groups(W, True)), p.D()
print("listed way by way: N, Q, swap classes, ideas, ideas by quotient", flush=True)
for name, p in (("largest of 4", order(4, lambda p: p.index(3))), ("second of 4", order(4, lambda p: p.index(2))), ("largest and smallest of 4", order(4, lambda p: (p.index(3), p.index(0)))),
                ("sort 3", order(3, lambda p: p)), ("middle of 3", order(3, lambda p: p.index(1))), *[(f"row {n}", row(n)) for n in (5, 6, 7, 8, 10, 12)]): print(" ", name, full(p), flush=True)
print("3 things:", [full(boolean(3, t)) for t in classes(3)])
C = classes(4); print("4 things: classes", len(C)); t0 = time.time(); bad = 0; R = []
for t in C:
    r = full(boolean(4, t)); R.append((t, r)); bad += r[1] != r[2] or r[3] != r[4]
print(" all listed; D:", Counter(r[3] for _, r in R), "largest N, Q", max(r[0] for _, r in R), max(r[1] for _, r in R), "disagreements inside", bad, f"{time.time()-t0:.0f} s", flush=True)
print("quotient only: N, D")
def net(goal):
    L = list(itertools.combinations(range(4), 2)); W = list(itertools.product((0, 1), repeat=6)); lab = []
    for x in W:
        E = [e for e, y in zip(L, x) if y]; comp = {v: {v} for v in range(4)}; cyc = 0
        for a, b in E:
            if comp[a] is comp[b]: cyc = 1
            else:
                m = comp[a] | comp[b]
                for v in m: comp[v] = m
        lab.append({"connected": len(comp[0]) == 4, "cycle": cyc, "lone": len({v for e in E for v in e}) < 4, "triangle": any(all(e in E for e in itertools.combinations(z, 2)) for z in itertools.combinations(range(4), 3))}[goal])
    return P([list(x) for x in W], lab)
G = [z for k in (1, 2) for z in itertools.combinations(range(5), k)]
for name, p in (("sort 4", order(4, lambda p: p)), ("row 24", row(24)), ("marked of 5", P([[int(i in z) for z in G] for i in range(5)], list(range(5)))), *[("network " + g, net(g)) for g in ("connected", "cycle", "lone", "triangle")], ("largest of 5", order(5, lambda p: p.index(4)))):
    t0 = time.time(); print(" ", name, p.N(p.top), p.D(), f"{time.time()-t0:.0f} s", flush=True)
p = order(5, lambda p: p); print("  sort 5: N", p.N(p.top))
