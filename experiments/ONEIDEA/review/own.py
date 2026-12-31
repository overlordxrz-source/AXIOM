"""Reviewer's own program (does not import ideas.py). Questions may have any number of answers.
Problem: ans[w][t] = answer, mu[w] weight, c[t] price, lab[w] result. State = sorted tuple of worlds.
Way at S: None (settled) or (t, (sub-way per block, blocks in order of answer)).
Local symmetries are found as permutations of WORLDS that carry blocks of open questions to blocks of open questions of the same price.
Classes are kept per state, without 'standard states'; classes(S) is a quotient over child classes, brute(S) lists every way."""
import sys
from collections import defaultdict
sys.setrecursionlimit(10000)

class P:
    def __init__(s, ans, lab, mu=None, c=None):
        s.a = ans; s.l = lab; s.mu = mu or [1]*len(ans); s.c = c or [1]*len(ans[0]); s.top = tuple(range(len(ans)))
        s.C = {}; s.B = {}; s.A = {}; s.K = {}; s.NN = {}
    def done(s, S): return len({s.l[w] for w in S}) == 1
    def blocks(s, S, t):
        k = (S, t)
        if k not in s.B:
            d = defaultdict(list)
            for w in S: d[s.a[w][t]].append(w)
            s.B[k] = tuple(tuple(d[x]) for x in sorted(d))
        return s.B[k]
    def open(s, S): return [t for t in range(len(s.c)) if len(s.blocks(S, t)) > 1]
    def best(s, S):
        """(least bill, first questions of best ways)"""
        if S not in s.C:
            if s.done(S): s.C[S] = (0, ())
            else:
                m = sum(s.mu[w] for w in S); v = {t: m*s.c[t] + sum(s.best(b)[0] for b in s.blocks(S, t)) for t in s.open(S)}
                lo = min(v.values()); s.C[S] = (lo, tuple(t for t in v if v[t] == lo))
        return s.C[S]
    def N(s, S):
        if s.done(S): return 1
        if S not in s.NN:
            n = 0
            for t in s.best(S)[1]:
                p = 1
                for b in s.blocks(S, t): p *= s.N(b)
                n += p
            s.NN[S] = n
        return s.NN[S]
    def ways(s, S):
        if s.done(S): return [None]
        out = []
        for t in s.best(S)[1]:
            part = [()]
            for b in s.blocks(S, t):
                W = s.ways(b); part = [p + (x,) for p in part for x in W]
            out += [(t, p) for p in part]
        return out
    # symmetries of the remaining problem at S: list of (world map dict, question map dict)
    def autos(s, S):
        if S in s.A: return s.A[S]
        O = s.open(S); parts = defaultdict(list)
        for t in O: parts[(s.c[t], frozenset(s.blocks(S, t)))].append(t)
        sep = {}
        for i in S:
            for j in S: sep[i, j] = tuple(sorted(s.c[t] for t in O if s.a[i][t] != s.a[j][t])) + (s.l[i] == s.l[j],)
        prof = {i: (s.mu[i], tuple(sorted(sep[i, j] for j in S))) for i in S}
        out = []; L = list(S)
        def go(k, g, used):
            if k == len(L):
                q = {}
                for (c, bl), ts in parts.items():
                    im = (c, frozenset(tuple(sorted(g[w] for w in b)) for b in bl))
                    if im not in parts or len(parts[im]) != len(ts): return
                    for t, u in zip(ts, parts[im]): q[t] = u
                out.append((dict(g), q)); return
            i = L[k]
            for j in S:
                if j in used or prof[i] != prof[j]: continue
                if all(sep[i, x] == sep[j, g[x]] for x in L[:k]):
                    g[i] = j; go(k+1, g, used | {j}); del g[i]
        go(0, {}, frozenset())
        idw = {w: w for w in S}
        for ts in parts.values():            # questions that say the same thing here may change places
            for t, u in zip(ts, ts[1:]):
                q = {x: x for x in O}; q[t] = u; q[u] = t; out.append((idw, q))
        s.A[S] = out; return out
    def ren(s, T, S, g):
        """image of way T at S; returns the way at g(S)"""
        if T is None: return None
        gw, gq = g; t, subs = T; u = gq[t]; S2 = tuple(sorted(gw[w] for w in S)); im = {}
        for b, x in zip(s.blocks(S, t), subs): im[tuple(sorted(gw[w] for w in b))] = s.ren(x, b, g)
        return (u, tuple(im[b] for b in s.blocks(S2, u)))
    def swap(s, T, S):
        """T = s then t everywhere: the way with t first"""
        q, subs = T; t = subs[0][0]; look = {}
        for b, x in zip(s.blocks(S, q), subs):
            for bb, y in zip(s.blocks(b, t), x[1]): look[bb] = y
        new = []
        for d in s.blocks(S, t):
            e = s.blocks(d, q); assert len(e) > 1, "swap not legal"
            new.append((q, tuple(look[x] for x in e)))
        return (t, tuple(new))
    def moves(s, T, S, sym):
        if T is None: return
        t, subs = T
        if all(x is not None for x in subs) and len({x[0] for x in subs}) == 1: yield s.swap(T, S)
        if sym:
            for g in s.autos(S): yield s.ren(T, S, g)
        for i, b in enumerate(s.blocks(S, t)):
            for z in s.moves(subs[i], b, sym): yield (t, subs[:i] + (z,) + subs[i+1:])
    def Q(s, T):
        d = {}
        def go(T, S, seen):
            if T is None:
                for w in S: d[w] = frozenset(seen)
                return
            for b, x in zip(s.blocks(S, T[0]), T[1]): go(x, b, seen + (T[0],))
        go(T, s.top, ()); return tuple(d[w] for w in s.top)
    def groups(s, W, sym):
        up = {x: x for x in W}
        def f(x):
            while up[x] != x: up[x] = up[up[x]]; x = up[x]
            return x
        for x in W:
            for y in s.moves(x, s.top, sym):
                assert y in up, "left the set"
                a, b = f(x), f(y)
                if a != b: up[a] = b
        d = defaultdict(list)
        for x in W: d[f(x)].append(x)
        return list(d.values())
    # quotient, one table of classes per actual state
    def cls(s, S):
        if S in s.K: return s.K[S]
        if s.done(S): s.K[S] = ({None: 0}, [[None]], [None]); return s.K[S]
        nodes = []
        for t in s.best(S)[1]:
            part = [()]
            for b in s.blocks(S, t): part = [p + (i,) for p in part for i in range(len(s.cls(b)[1]))]
            nodes += [(t, p) for p in part]
        up = {x: x for x in nodes}
        def f(x):
            while up[x] != x: up[x] = up[up[x]]; x = up[x]
            return x
        def join(x, y):
            x, y = f(x), f(y)
            if x != y: up[x] = y
        for t, p in nodes:
            T = (t, tuple(s.cls(b)[2][i] for b, i in zip(s.blocks(S, t), p)))
            for g in s.autos(S):
                u, subs = s.ren(T, S, g); join((t, p), (u, tuple(s.of(x, b) for x, b in zip(subs, s.blocks(S, u)))))
            B = s.blocks(S, t)
            if any(s.done(b) for b in B): continue
            mem = [s.cls(b)[1][i] for b, i in zip(B, p)]
            for u in set.intersection(*[{y[0] for y in m} for m in mem]):
                ch = [{}]
                for b, m in zip(B, mem):
                    opts = [dict(zip(s.blocks(b, u), y[1])) for y in m if y[0] == u]; ch = [{**a, **o} for a in ch for o in opts]
                for look in ch:
                    join((t, p), (u, tuple(s.cls(d)[0][(t, tuple(look[x] for x in s.blocks(d, t)))] for d in s.blocks(S, u))))
        num = {}; mem = []; rep = []; r = {}
        for x in nodes:
            k = f(x)
            if k not in r: r[k] = len(mem); mem.append([]); rep.append((x[0], tuple(s.cls(b)[2][i] for b, i in zip(s.blocks(S, x[0]), x[1]))))
            num[x] = r[k]; mem[r[k]].append(x)
        s.K[S] = (num, mem, rep); return s.K[S]
    def of(s, T, S):
        if T is None: return 0
        return s.cls(S)[0][(T[0], tuple(s.of(x, b) for x, b in zip(T[1], s.blocks(S, T[0]))))]
    def D(s): return len(s.cls(s.top)[1])
    def kinds(s):
        uw = {w: w for w in s.top}; ut = {t: t for t in range(len(s.c))}
        def f(u, x):
            while u[x] != x: x = u[x]
            return x
        for gw, gq in s.autos(s.top):
            for w in gw: uw[f(uw, w)] = f(uw, gw[w])
            for t in gq: ut[f(ut, t)] = f(ut, gq[t])
        return [f(uw, w) for w in s.top], [f(ut, t) for t in range(len(s.c))]

def boolean(n, tab, mu=None, c=None): return P([[(x >> i) & 1 for i in range(n)] for x in range(1 << n)], [(tab >> x) & 1 for x in range(1 << n)], mu, c)
def classes(n):
    import itertools
    size = 1 << n; seen = set(); out = []; tr = []
    for p in itertools.permutations(range(n)):
        for m in range(size): tr.append([sum((((x ^ m) >> i) & 1) << p[i] for i in range(n)) for x in range(size)])
    full = (1 << size) - 1
    for t in range(1 << size):
        if t in seen: continue
        orb = {sum(((t >> g[x]) & 1) << x for x in range(size)) for g in tr}; orb |= {full ^ u for u in orb}; seen |= orb
        if all(any(((t >> x) ^ (t >> (x ^ (1 << i)))) & 1 for x in range(size)) for i in range(n)): out.append(t)
    return out
def order(k, goal, **kw):
    import itertools
    W = list(itertools.permutations(range(k))); pr = list(itertools.combinations(range(k), 2))
    return P([[int(p[a] < p[b]) for a, b in pr] for p in W], [goal(p) for p in W], **kw)
def row(n): return P([[int(i > j) for j in range(n-1)] for i in range(n)], list(range(n)))
