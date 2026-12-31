"""EXPLORATORY, after the registered count. Forecasts written before running: share with one idea among functions drawn by lot: 4 things .85, 5 things .55;
rows: D grows without bound; sort 5: D > 10; largest of 5: D > 3."""
import random, sys, time
from collections import Counter
from ideas import *
from count import order, orbits, trio
sys.stdout.reconfigure(line_buffering=True)
print("CONFIRMATION, every best way listed: N, Q, swap classes, ideas")
for name, p in (("largest of 4", order(4, lambda p: p.index(3))),):   # sort 4 has 27,744 ways: listing them all took over 9 minutes, stopped
    ow, ot = orbits(*p); print("", name, "| kinds of worlds and of questions under the problem's symmetry:", len(set(ow)), len(set(ot)), "|", brute(Problem(*p)))
P = Problem(*order(4, lambda p: p.index(3))); names = [a + b for a, b in itertools.combinations("abcd", 2)]
def show(T): return "." if T == () else f"{names[T[0]]}({show(T[1])},{show(T[2])})"
S = tuple(range(24)); num, mem = P.classes(P.rep(S)[0])
kinds = {}
for T in P.list_(S):
    # does the second question use the two things not yet asked (cup), after answer 0 and after answer 1?
    sec = tuple(sorted("cup" if not set(names[T[0]]) & set(names[x[0]]) else "chain" for x in T[1:])); kinds.setdefault(sec, []).append(T)
for k, v in kinds.items(): print("  second question", k, ":", len(v), "ways, e.g.", show(v[0]))
rnd = random.Random(5)
for n, m in ((4, 400), (5, int(sys.argv[1]))):
    t0 = time.time(); D = Counter(); Ds = Counter(); N = []
    for _ in range(m):
        w, c = logic(n, rnd.getrandbits(1 << n)); S = tuple(range(len(w)))
        if Problem(w, c).done(S): continue
        a = Problem(w, c); D[a.count()] += 1; N.append(a.N(S))
        if n == 5 and len(N) > 100: continue
        ow, ot = orbits(w, c); x = {o: rnd.randint(1, 10**6) for o in ow}; y = {o: rnd.randint(1, 10**6) for o in ot}
        w2 = [(z[0], x[o], z[2]) for z, o in zip(w, ow)]; Ds[Problem(w2, [y[o] for o in ot]).count()] += 1
    k = sum(D.values()); print(f"functions of {n} things by lot: {k}; one idea in {D[1] / k:.3f}; middle N {sorted(N)[k // 2]}; D {sorted(D.items())}; prices forced equal only by symmetry: D {sorted(Ds.items())} ({time.time() - t0:.0f} s)")
r = []
for n in range(2, 33):
    w = ([(tuple(int(i > j) for j in range(n - 1)), 1, i) for i in range(n)], [1] * (n - 1)); P = Problem(*w); r.append((n, P.N(tuple(range(n))), P.count()))
print("place in a row of n: (n, N, D)", r)
for name, p in (("largest of 5", order(5, lambda p: p.index(4))), ("middle of 5", order(5, lambda p: p.index(2))), ("sort 5", order(5, lambda p: p))):
    t0 = time.time(); P = Problem(*p, cap=3000000)
    try: d = P.count()
    except OverflowError: d = "too many"
    print(name, "N", P.N(tuple(range(120))), "D", d, f"({time.time() - t0:.0f} s)")
