"""Reviewer's own exact game engine (independent of exist_pay.py).
A world = tuple of reading vectors over F_p (tuple of length N). Looks are per reading or per entry.
Task 'plan': stop when the fully inspected readings span q (same in all consistent worlds).
Task 'cheap': stop when some fully inspected set S spans q and |S| = f_w(q) for every consistent w.
D(X): exact minimax. Dpi: looks to make the class unique. DFC(C): F-valid strategies, cost max over targets in C.
"""
import itertools, sys
sys.setrecursionlimit(100000)

def rank_mod(rows, p):
    rows = [list(r) for r in rows]; rk = 0
    if not rows: return 0
    for c in range(len(rows[0])):
        piv = next((i for i in range(rk, len(rows)) if rows[i][c] % p), None)
        if piv is None: continue
        rows[rk], rows[piv] = rows[piv], rows[rk]; inv = pow(rows[rk][c], p - 2, p)
        rows[rk] = [x * inv % p for x in rows[rk]]
        for i in range(len(rows)):
            if i != rk and rows[i][c] % p:
                f = rows[i][c]; rows[i] = [(x - f * y) % p for x, y in zip(rows[i], rows[rk])]
        rk += 1
    return rk

class Game:
    def __init__(s, worlds, sups, q, p, per_entry, task='plan'):
        s.W = worlds; s.sups = sups; s.q = tuple(q); s.p = p; s.n = len(sups); s.task = task
        s.looks = [(i, u) for i in range(s.n) for u in sups[i]] if per_entry else [(i, None) for i in range(s.n)]
        s.need = [[k for k, (i, u) in enumerate(s.looks) if i == r] for r in range(s.n)]
        s._cert = {}; s._f = {}; s._ms = {}
    def val(s, w, k):
        i, u = s.looks[k]; R = s.W[w][i]
        return R if u is None else R[u]
    def full(s, mask):
        return sum(1 << r for r in range(s.n) if all(mask >> k & 1 for k in s.need[r]))
    def spans(s, w, Rm):
        key = (Rm, tuple(s.W[w][r] for r in range(s.n) if Rm >> r & 1))
        if key not in s._cert:
            rows = [s.W[w][r] for r in range(s.n) if Rm >> r & 1]
            s._cert[key] = rank_mod(rows, s.p) == rank_mod(rows + [s.q], s.p)
        return s._cert[key]
    def minsize(s, w, Rm):
        key = (Rm, tuple(s.W[w][r] for r in range(s.n) if Rm >> r & 1))
        if key not in s._ms:
            best = 99; rs = [r for r in range(s.n) if Rm >> r & 1]
            for k in range(0, len(rs) + 1):
                for S in itertools.combinations(rs, k):
                    if s.spans(w, sum(1 << r for r in S)): best = k; break
                if best < 99: break
            s._ms[key] = best
        return s._ms[key]
    def f(s, w):
        if w not in s._f: s._f[w] = s.minsize(w, (1 << s.n) - 1)
        return s._f[w]
    def done(s, mask, cs):
        Rm = s.full(mask)
        if s.task == 'plan': return s.spans(cs[0], Rm)
        m = s.minsize(cs[0], Rm)
        return m < 99 and all(s.f(w) == m for w in cs)
    def split(s, cs, k):
        g = {}
        for w in cs: g.setdefault(s.val(w, k), []).append(w)
        return [tuple(v) for v in g.values()]
    def D(s, cands, stop=None):
        stop = stop or s.done; memo = {}
        def go(mask, cs):
            key = (mask, cs)
            if key in memo: return memo[key]
            if stop(mask, cs): memo[key] = 0; return 0
            best = 10 ** 9
            for k in range(len(s.looks)):
                if mask >> k & 1: continue
                v = 1 + max(go(mask | 1 << k, c) for c in s.split(cs, k))
                if v < best: best = v
            memo[key] = best; return best
        return go(0, tuple(sorted(cands)))
    def DFC(s, F, C):
        """F-valid strategies (stop only when done for all consistent F-worlds); cost = max over targets in C"""
        Cs = set(C); memo = {}
        def go(mask, cs):
            key = (mask, cs)
            if key in memo: return memo[key]
            if not any(w in Cs for w in cs): return -1
            if s.done(mask, cs): memo[key] = 0; return 0
            best = 10 ** 9
            for k in range(len(s.looks)):
                if mask >> k & 1: continue
                v = 1 + max(go(mask | 1 << k, c) for c in s.split(cs, k))
                if v < best: best = v
            memo[key] = best; return best
        return go(0, tuple(sorted(F)))
    def budgeted(s, F, C, b0):
        """among F-valid strategies whose worst case over F is <= b0: least worst case over targets in C"""
        Cs = set(C); memoD = {}; memo = {}
        def d(mask, cs):
            key = (mask, cs)
            if key in memoD: return memoD[key]
            if s.done(mask, cs): memoD[key] = 0; return 0
            memoD[key] = min(1 + max(d(mask | 1 << k, c) for c in s.split(cs, k)) for k in range(len(s.looks)) if not mask >> k & 1)
            return memoD[key]
        def g(mask, cs, b):
            key = (mask, cs, b)
            if key in memo: return memo[key]
            if d(mask, cs) > b: return 10 ** 9
            if not any(w in Cs for w in cs): return -1
            if s.done(mask, cs): return 0
            best = 10 ** 9
            for k in range(len(s.looks)):
                if mask >> k & 1: continue
                ch = s.split(cs, k)
                if max(d(mask | 1 << k, c) for c in ch) > b - 1: continue
                v = 1 + max(g(mask | 1 << k, c, b - 1) for c in ch)
                best = min(best, v)
            memo[key] = best; return best
        return g(0, tuple(sorted(F)), b0)
    def fixes(s, F, cls):
        """does every state that completes the task fix the class?"""
        L = len(s.looks)
        for mask in range(1 << L):
            grp = {}
            for w in F: grp.setdefault(tuple(s.val(w, k) for k in range(L) if mask >> k & 1), []).append(w)
            for v in grp.values():
                if s.done(mask, tuple(v)) and len({cls[w] for w in v}) > 1: return False
        return True
