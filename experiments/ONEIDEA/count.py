"""The registered count (research/preregistrations/ONEIDEA.md)."""
import itertools, random, time
from collections import Counter
from ideas import Problem, brute, logic, logic_classes


def trio(w, c):
    S = tuple(range(len(w))); a, b = Problem(w, c), Problem(w, c, False)
    try: q = b.count()
    except OverflowError: q = None
    try: d = a.count()
    except OverflowError: d = None
    return a.N(S), q, d


def orbits(w, c):
    """worlds and questions that a symmetry of the whole problem exchanges"""
    P = Problem(w, c); S = tuple(range(len(w))); at = {x[0]: i for i, x in enumerate(w)}
    uw = list(range(len(w))); ut = list(range(len(c)))

    def f(u, x):
        while u[x] != x: x = u[x]
        return x
    for g in P.maps(S, S):
        for t in g: ut[f(ut, t)] = f(ut, g[t][0])
        for i, x in enumerate(w):
            v = [0] * len(c)
            for t in g: v[g[t][0]] = x[0][t] ^ g[t][1]
            j = at[tuple(v)]; uw[f(uw, i)] = f(uw, j)
    return [f(uw, i) for i in range(len(w))], [f(ut, t) for t in range(len(c))]


def logic_part(n, rnd):
    C = logic_classes(n); U = []; S = {"near": [], "wide": []}; G = []; ex = []
    for t in C:
        w, c = logic(n, t); U.append(trio(w, c)); ow, ot = orbits(w, c)
        for kind, lo, hi in (("near", 10**6, 10**6 + 1000), ("wide", 1, 10**6)):
            for _ in range(5):
                a = {o: rnd.randint(lo, hi) for o in ow}; b = {o: rnd.randint(lo, hi) for o in ot}
                w2, c2 = logic(n, t, [a[o] for o in ow], [b[o] for o in ot]); r = trio(w2, c2); S[kind].append((t,) + r)
                if r[2] > 1 and len(ex) < 6: ex.append((t, [a[o] for o in ow], [b[o] for o in ot], r))
        for _ in range(2):
            w2, c2 = logic(n, t, [rnd.randint(1, 10**6) for _ in ow], [rnd.randint(1, 10**6) for _ in ot]); G.append(trio(w2, c2))
    return C, U, S, G, ex


def order(k, goal):
    pairs = list(itertools.combinations(range(k), 2))
    return [(tuple(int(p[a] < p[b]) for a, b in pairs), 1, goal(p)) for p in itertools.permutations(range(k))], [1] * len(pairs)


def network(goal):
    L = list(itertools.combinations(range(4), 2)); w = []
    for x in itertools.product((0, 1), repeat=6):
        E = [e for e, y in zip(L, x) if y]; up = list(range(4)); cyc = 0
        for a, b in E:
            while up[a] != a: a = up[a]
            while up[b] != b: b = up[b]
            if a == b: cyc = 1
            else: up[a] = b
        parts = sum(up[i] == i for i in range(4)); deg = Counter(v for e in E for v in e)
        tri = any(all(e in E for e in itertools.combinations(z, 2)) for z in itertools.combinations(range(4), 3))
        w.append((x, 1, int({"connected": parts == 1, "triangle": tri, "lone point": len(deg) < 4, "cycle": cyc}[goal])))
    return w, [1] * 6


def others():
    pos = lambda p, r: p.index(r)
    yield "sort 3", order(3, lambda p: p)
    yield "sort 4", order(4, lambda p: p)
    yield "largest of 4", order(4, lambda p: pos(p, 3))
    yield "second largest of 4", order(4, lambda p: pos(p, 2))
    yield "largest and smallest of 4", order(4, lambda p: (pos(p, 3), pos(p, 0)))
    yield "middle of 3", order(3, lambda p: pos(p, 1))
    for n in range(4, 9):
        yield f"place in a row of {n}", ([(tuple(int(i > j) for j in range(n - 1)), 1, i) for i in range(n)], [1] * (n - 1))
    g = [z for k in (1, 2) for z in itertools.combinations(range(5), k)]
    yield "marked thing among 5, any group", ([(tuple(int(i in z) for z in g), 1, i) for i in range(5)], [1] * len(g))
    for q in ("connected", "triangle", "lone point", "cycle"): yield "network on 4 points: " + q, network(q)


if __name__ == "__main__":
    rnd = random.Random(20261231)
    for n in (3, 4):
        C, U, S, G, ex = logic_part(n, rnd); k = len(C)
        print(f"\nLOGIC, {n} things: {k} classes")
        print(" equal prices: D = 1 in", sum(d == 1 for _, _, d in U), "of", k, f"({sum(d == 1 for _, _, d in U) / k:.3f}); N = 1 in", sum(x[0] == 1 for x in U),
              "; one Q in", sum(q == 1 for _, q, _ in U))
        more = [x for x in U if x[0] > 1]; print(" of", len(more), "classes with N > 1: D = 1 in", sum(x[2] == 1 for x in more))
        print(" D:", sorted(Counter(x[2] for x in U).items())); print(" largest N, Q, D:", max(x[0] for x in U), max(x[1] for x in U), max(x[2] for x in U))
        for kind in S:
            by = Counter(); [by.update([t]) for t, _, _, d in S[kind] if d > 1]
            print(f" symmetric, {kind}: draws with D > 1:", sum(by.values()), "of", len(S[kind]), "; classes concerned:", len(by), "; draws with N > 1:", sum(r[1] > 1 for r in S[kind]), "; largest N, Q:", max(r[1] for r in S[kind]), max(r[2] for r in S[kind]))
        print(" classes with D = 1 in all ten draws:", k - len({t for z in S.values() for t, _, _, d in z if d > 1}))
        print(" free prices (control, must be one Q):", sum(q == 1 for _, q, _ in G), "of", len(G), "; N > 1 in", sum(x[0] > 1 for x in G))
        for t, a, b, r in ex:
            print("  example", t, "weights", a, "prices", b, "N, Q, D", r, "listed one by one:", brute(Problem(*logic(n, t, a, b))) if r[0] <= 600 else "-")
    print("\nOTHER FIELDS, equal prices: worlds, questions, N best ways, different Q, D ideas")
    ok = tot = 0
    for name, (w, c) in others():
        s = time.time(); r = trio(w, c); print(f" {name}: {len(w)}, {len(c)} | N {r[0]} | Q {r[1]} | D {r[2]}   ({time.time() - s:.0f} s)", flush=True)
        if r[0] > 1: tot += 1; ok += r[2] == 1
    print(f" with N > 1: {tot}, of them D = 1: {ok}")
