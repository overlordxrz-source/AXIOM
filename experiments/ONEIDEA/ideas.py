"""N best ways of asking, and how many ideas they are (ONEIDEA). Exact whole numbers. Questions have two answers.
A problem: worlds = list of (answers as tuple of 0/1, weight, label); prices per question. A state = the worlds still possible.
classes(sym=True): ways joined by swaps and local symmetries (D). classes(sym=False): by swaps only (= number of different Q)."""
import itertools, random, sys
from collections import Counter, defaultdict
sys.setrecursionlimit(10000)


class Problem:
    def __init__(self, worlds, prices, sym=True, cap=200000):
        self.w = worlds; self.c = prices; self.sym = sym; self.cap = cap
        self.costs = {}; self.reps = defaultdict(list); self.where = {}; self.data = {}; self.ways = {}

    # ---- exact cheapest bill and the questions that may start a best way
    def open_(self, S):
        return [t for t in range(len(self.c)) if len({self.w[i][0][t] for i in S}) == 2]

    def split(self, S, t):
        return tuple(tuple(i for i in S if self.w[i][0][t] == a) for a in (0, 1))

    def done(self, S):
        return len({self.w[i][2] for i in S}) == 1

    def cost(self, S):
        if S in self.costs: return self.costs[S][0]
        if self.done(S): self.costs[S] = (0, ()); return 0
        m = sum(self.w[i][1] for i in S); v = {}
        for t in self.open_(S):
            a, b = self.split(S, t); v[t] = m * self.c[t] + self.cost(a) + self.cost(b)
        best = min(v.values()); self.costs[S] = (best, tuple(t for t in v if v[t] == best)); return best

    def N(self, S):
        if self.done(S): return 1
        if S not in self.ways:
            self.cost(S); n = 0
            for t in self.costs[S][1]:
                a, b = self.split(S, t); n += self.N(a) * self.N(b)
            self.ways[S] = n
        return self.ways[S]

    # ---- renamings from state S onto state R: question -> (question, flipped or not)
    def key(self, S):
        T = self.open_(S); lab = Counter(self.w[i][2] for i in S)
        q = sorted((self.c[t], tuple(sorted(tuple(sorted((self.w[i][1], lab[self.w[i][2]]) for i in p)) for p in self.split(S, t)))) for t in T)
        return (len(S), tuple(q))

    def maps(self, S, R):
        """all renamings, one after another"""
        TS, TR = self.open_(S), self.open_(R)
        if len(TS) != len(TR) or len(S) != len(R): return
        W = self.w; ls = Counter(W[i][2] for i in S); lr = Counter(W[i][2] for i in R)
        r0 = {i: (W[i][1], lr[W[i][2]]) for i in R}; s0 = {i: (W[i][1], ls[W[i][2]]) for i in S}

        def go(k, used, m, ps, pr):
            if k == len(TS):
                # worlds are told apart by the open questions, or are interchangeable: compare the groups with their results
                gs, gr = defaultdict(list), defaultdict(list)
                for i in S: gs[ps[i]].append(i)
                for i in R: gr[pr[i]].append(i)
                fwd, bwd = {}, {}
                for g in gs:
                    a = {W[i][2] for i in gs[g]}; b = {W[i][2] for i in gr[g]}
                    if len(a) != 1 or len(b) != 1: raise ValueError("worlds not told apart")
                    a, b = a.pop(), b.pop()
                    if fwd.setdefault(a, b) != b or bwd.setdefault(b, a) != a: return
                yield dict(m); return
            t = TS[k]
            for u in TR:
                if u in used or self.c[u] != self.c[t]: continue
                for f in (0, 1):
                    p2 = {i: ps[i] + (W[i][0][t] ^ f,) for i in S}; q2 = {i: pr[i] + (W[i][0][u],) for i in R}
                    if Counter(p2.values()) != Counter(q2.values()): continue
                    m[t] = (u, f); yield from go(k + 1, used | {u}, m, p2, q2); del m[t]
        yield from go(0, frozenset(), {}, {i: s0[i] for i in S}, {i: r0[i] for i in R})

    def rep(self, S):
        """standard state of the same form, with one renaming onto it"""
        if S in self.where: return self.where[S]
        if self.done(S): self.data[()] = ({(): 0}, [[()]]); self.where[S] = ((), {}); return self.where[S]   # settled: nothing left to rename
        if not self.sym: self.where[S] = (S, {t: (t, 0) for t in self.open_(S)}); return self.where[S]
        k = self.key(S)
        for R in self.reps[k]:
            m = next(self.maps(S, R), None)
            if m is not None: self.where[S] = (R, m); return self.where[S]
        self.reps[k].append(S); self.where[S] = (S, {t: (t, 0) for t in self.open_(S)}); return self.where[S]

    # ---- classes of best ways at a standard state; nodes are (question, class after answer 0, class after answer 1)
    def classes(self, S):
        """S standard. returns (find: node -> class number, members: class number -> nodes)"""
        if S in self.data: return self.data[S]
        if self.done(S): self.data[S] = ({(): 0}, [[()]]); return self.data[S]
        self.cost(S); nodes = []
        kids = {}
        for t in self.costs[S][1]:
            kids[t] = [self.rep(p) for p in self.split(S, t)]
            n = [len(self.classes(R)[1]) for R, _ in kids[t]]
            if len(nodes) + n[0] * n[1] > self.cap: raise OverflowError
            nodes += [(t, i, j) for i in range(n[0]) for j in range(n[1])]
        up = {x: x for x in nodes}

        def find(x):
            while up[x] != x: up[x] = up[up[x]]; x = up[x]
            return x

        def join(x, y):
            x, y = find(x), find(y)
            if x != y: up[x] = y
        if self.sym:
            for g in self.maps(S, S):   # local symmetries of the whole remaining problem
                for t in kids:
                    u, f = g[t]
                    # child a of t goes onto child a^f of u; carry class numbers through the standard states
                    tr = []
                    for a in (0, 1):
                        R1, m1 = kids[t][a]; R2, m2 = kids[u][a ^ f]
                        assert R1 is R2 or R1 == R2
                    n0, n1 = len(self.classes(kids[t][0][0])[1]), len(self.classes(kids[t][1][0])[1])
                    for i in range(n0):
                        for j in range(n1): join((t, i, j), (u, i, j) if f == 0 else (u, j, i))
        for x in nodes:
            s = x[0]; sub = []
            for a in (0, 1):
                R, m = kids[s][a]; mem = self.classes(R)[1][x[1 + a]]; by = defaultdict(list)
                back = {m[t][0]: (t, m[t][1]) for t in m}
                for y in mem:
                    if y == (): continue
                    t, f = back[y[0]]                      # question t of S, answers flipped by f
                    by[t].append((y[1 + (0 ^ f)], y[1 + (1 ^ f)]))   # classes after t = 0 and t = 1
                sub.append(by)
            for t in sub[0]:
                if t not in sub[1]: continue
                P = self.split(S, t)
                for d0 in sub[0][t]:
                    for d1 in sub[1][t]:
                        e = []
                        for b in (0, 1):
                            R, m = self.rep(P[b]); u, f = m[s]
                            y = (u, d0[b], d1[b]) if f == 0 else (u, d1[b], d0[b])
                            e.append(self.classes(R)[0][y])
                        join(x, (t, e[0], e[1]))
        roots = {}; members = []; num = {}
        for x in nodes:
            r = find(x)
            if r not in roots: roots[r] = len(members); members.append([])
            num[x] = roots[r]; members[roots[r]].append(x)
        self.data[S] = (num, members); return self.data[S]

    def count(self):
        S = tuple(range(len(self.w))); R, _ = self.rep(S)
        return len(self.classes(R)[1])

    # ---- every best way written out (small problems only)
    def list_(self, S):
        if self.done(S): return [()]
        self.cost(S); out = []
        for t in self.costs[S][1]:
            a, b = self.split(S, t)
            out += [(t, x, y) for x in self.list_(a) for y in self.list_(b)]
        return out


def brute(P):
    """N, number of different Q, number of ideas, by listing every best way; symmetries applied at every place of the written-out way"""
    S = tuple(range(len(P.w))); ways = P.list_(S); up = {x: x for x in ways}

    def find(x):
        while up[x] != x: x = up[x]
        return x

    def Q(T, V, seen=()):
        if T == (): return {i: frozenset(seen) for i in V}
        a, b = P.split(V, T[0]); d = Q(T[1], a, seen + (T[0],)); d.update(Q(T[2], b, seen + (T[0],))); return d

    def ren(T, g):
        if T == (): return ()
        u, f = g[T[0]]; x, y = ren(T[1], g), ren(T[2], g); return (u, x, y) if f == 0 else (u, y, x)
    auto = {}

    def moves(T, V, sym):
        if T == (): return
        t, x, y = T; a, b = P.split(V, t)
        if x != () and y != () and x[0] == y[0]: yield (x[0], (t, x[1], y[1]), (t, x[2], y[2]))
        if sym:
            if V not in auto: auto[V] = list(P.maps(V, V))
            for g in auto[V]: yield ren(T, g)
        for z in moves(x, a, sym): yield (t, z, y)
        for z in moves(y, b, sym): yield (t, x, z)

    def groups(sym):
        for x in ways: up[x] = x
        for x in ways:
            for y in moves(x, S, sym):
                assert y in up, "a move left the best ways"
                a, b = find(x), find(y)
                if a != b: up[a] = b
        return len({find(x) for x in ways})
    qs = len({tuple(sorted(Q(T, S).items())) for T in ways})
    return len(ways), qs, groups(False), groups(True)


def logic(n, table, weights=None, prices=None):
    return [((tuple((x >> i) & 1 for i in range(n))), 1 if weights is None else weights[x], (table >> x) & 1) for x in range(1 << n)], prices or [1] * n


def logic_classes(n):
    """one function per class under renaming things, answers and results; only those that use every thing"""
    size = 1 << n; full = (1 << size) - 1; gens = []
    for i in range(n): gens.append([x ^ (1 << i) for x in range(size)])
    for i in range(n - 1):
        gens.append([(x & ~(3 << i)) | (((x >> i) & 1) << (i + 1)) | (((x >> (i + 1)) & 1) << i) for x in range(size)])
    seen = bytearray(1 << size); out = []
    for t in range(1 << size):
        if seen[t]: continue
        seen[t] = 1; st = [t]
        while st:
            u = st.pop()
            for v in [full ^ u] + [sum(((u >> p[x]) & 1) << x for x in range(size)) for p in gens]:
                if not seen[v]: seen[v] = 1; st.append(v)
        if all(any(((t >> x) ^ (t >> (x ^ (1 << i)))) & 1 for x in range(size)) for i in range(n)): out.append(t)
    return out
