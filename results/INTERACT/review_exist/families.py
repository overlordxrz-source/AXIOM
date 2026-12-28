"""Reviewer's constructed families, exact games. Usage: families.py PART
B: shortcut + broom (per reading, F3, L=3): a fixed on {x0,u}, b on {x0,u}; C1: b independent of a (plan {a,b}); C2: b ~ a.
T: tightness control of s' <= Dpi: broom L=3, partition by the live place.
C: exact renamed copies of a generic solved twin (broom, P = 2^31-1) against the class (broom over F3)."""
import itertools, random, sys, time
from game import Game
P = 2 ** 31 - 1

def broom_worlds_F3(L, extra=None):
    """unknowns x0=0, y_i = 1+i (and u = L+1 if extra); readings r_i, s_i (then a, b). exactly one live place."""
    vecs = [(1, 1), (1, 2), (2, 1), (2, 2)]
    prop = lambda a, b: (a[0] * b[1] - a[1] * b[0]) % 3 == 0
    N = L + 1 + (1 if extra else 0); out = []
    for live in range(L):
        per = []
        for i in range(L):
            opts = [(r, s) for r in vecs for s in vecs if prop(r, s) != (i == live)]
            per.append(opts)
        for choice in itertools.product(*per):
            R = []
            for i, (r, s) in enumerate(choice):
                for v in (r, s):
                    w = [0] * N; w[0] = v[0]; w[1 + i] = v[1]; R.append(tuple(w))
            out.append((live, R))
    sups = []
    for i in range(L): sups += [(0, 1 + i), (0, 1 + i)]
    return N, sups, out

def partB(L=3):
    N, sups, bw = broom_worlds_F3(L, extra=True); u = L + 1
    a = [0] * N; a[0] = 1; a[u] = 1; a = tuple(a)
    worlds = []; cls = []
    for live, R in bw:
        for bv in [(1, 1), (1, 2), (2, 1), (2, 2)]:
            b = [0] * N; b[0] = bv[0]; b[u] = bv[1]
            worlds.append(tuple(R) + (a, tuple(b))); cls.append(0 if bv[0] != bv[1] else 1)  # (1,1),(2,2) ~ a
    sups2 = sups + [(0, u), (0, u)]; q = [0] * N; q[0] = 1
    G = Game(worlds, sups2, q, 3, False, 'plan'); idx = list(range(len(worlds)))
    t0 = time.time()
    DF = G.D(idx); C1 = [w for w in idx if cls[w] == 0]; C2 = [w for w in idx if cls[w] == 1]
    DC1 = G.D(C1); DC2 = G.D(C2); Dpi = G.D(idx, stop=lambda m, cs: len({cls[w] for w in cs}) == 1)
    DFC1 = G.DFC(idx, C1); mm = G.budgeted(idx, C1, DF)
    print(f"B  shortcut+broom L={L}, per reading, {len(worlds)} worlds: D(F)={DF} D(C1)={DC1} D(C2)={DC2} Dpi={Dpi} | s(C1)=D(F)-D(C1)={DF-DC1} | "
          f"class-first rival on C1 targets DFC={DFC1}, s'={DFC1-DC1} | minimax rival (worst over F = D(F)) on C1 targets: {mm} | {time.time()-t0:.1f}s", flush=True)

def partT(L=3):
    N, sups, bw = broom_worlds_F3(L); q = [0] * N; q[0] = 1
    worlds = [tuple(R) for _, R in bw]; cls = [live for live, _ in bw]
    G = Game(worlds, sups, q, 3, False, 'plan'); idx = list(range(len(worlds)))
    DF = G.D(idx); Dpi = G.D(idx, stop=lambda m, cs: len({cls[w] for w in cs}) == 1)
    C = [w for w in idx if cls[w] == 0]; DC = G.D(C); DFC = G.DFC(idx, C)
    print(f"T  broom L={L}, per reading, partition by live place: D(F)={DF} Dpi={Dpi} D(C)={DC} DFC(C)={DFC} s'={DFC-DC} (= Dpi: tight)", flush=True)
    for L2 in (2,):
        N2, sups2, bw2 = broom_worlds_F3(L2); q2 = [0] * N2; q2[0] = 1
        G2 = Game([tuple(R) for _, R in bw2], sups2, q2, 3, True, 'plan')
        print(f"T  class (broom, all places alike, F3) per entry L={L2}: D = {G2.D(list(range(len(bw2))))} (4L = {4*L2})", flush=True)
    print(f"T  class (broom, F3) per reading L={L}: D = {DF} (2L = {2*L})", flush=True)

def copies(L, per_entry, r):
    """twin with generic weights over P; all renamings: place permutations and r/s swaps inside a place"""
    N = L + 1; live = 0; tw = []
    for i in range(L):
        a = (r.randrange(1, P), r.randrange(1, P))
        if i == live:
            while True:
                b = (r.randrange(1, P), r.randrange(1, P))
                if (a[0] * b[1] - a[1] * b[0]) % P: break
        else:
            m = r.randrange(2, P); b = (a[0] * m % P, a[1] * m % P)
        tw.append((a, b))
    worlds = set()
    for perm in itertools.permutations(range(L)):
        for flips in itertools.product([0, 1], repeat=L):
            R = [None] * (2 * L)
            for i in range(L):
                j = perm[i]; a, b = tw[i]
                if flips[i]: a, b = b, a
                for k, v in enumerate((a, b)):
                    w = [0] * N; w[0] = v[0]; w[1 + j] = v[1]; R[2 * j + k] = tuple(w)
            worlds.add(tuple(R))
    worlds = sorted(worlds); sups = []
    for i in range(L): sups += [(0, 1 + i), (0, 1 + i)]
    q = [0] * N; q[0] = 1
    G = Game(worlds, sups, q, P, per_entry, 'plan')
    return len(worlds), G.D(list(range(len(worlds))))

if __name__ == '__main__':
    part = sys.argv[1]; r = random.Random(5)
    if part == 'B': partB(3)
    if part == 'T': partT(3)
    if part == 'C':
        for L, pe in ((2, False), (3, False), (4, False), (2, True), (3, True)):
            t0 = time.time(); n, d = copies(L, pe, r)
            print(f"C  copies of a generic twin, L={L}, {'per entry' if pe else 'per reading'}: {n} worlds, D(copies) = {d}  "
                  f"(class: {'4L = ' + str(4*L) if pe else '2L = ' + str(2*L)}; floor of Thm 18: p = {L}; claimed L+3 / L+1 = {L+3 if pe else L+1}) {time.time()-t0:.1f}s", flush=True)
