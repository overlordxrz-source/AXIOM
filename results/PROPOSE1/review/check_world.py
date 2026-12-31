"""Independent checks of world.py: closure sound/complete (own slow fixpoint), depth accounting (own bill), degenerate operations, overlap of families."""
import sys, os; sys.path.insert(0, os.path.abspath('../../../experiments/PROPOSE1'))
import numpy as np; from life import *; from world import *
r = np.random.default_rng(77)
TERM = {}
def tree(t): return 'xyz'[t] if t < 3 else (int(OP[t]), tree(L[t]), tree(R[t]))
TR = [tree(t) for t in range(T)]; ID = {x: i for i, x in enumerate(TR)}
def sub(x, m): return m[x] if isinstance(x, str) else (x[0], sub(x[1], m), sub(x[2], m))
def length(x): return 0 if isinstance(x, str) else 1 + length(x[1]) + length(x[2])
def slow(laws):                                            # own closure: all instances by brute force, congruence by naive union-find
    p = list(range(T))
    def f(i):
        while p[i] != i: p[i] = p[p[i]]; i = p[i]
        return i
    small = TR[:3 + 27]                                    # size 0..1
    subs = TR[:IN]
    for s, t in laws:
        used = [c for c in 'xyz' if c in str(TR[s]) + str(TR[t])]
        G = [TR[start[n]:start[n + 1]] for n in range(4)]
        for z in (z for nn in product(range(4), repeat=len(used)) if sum(nn) <= 3 for z in product(*[G[n] for n in nn])):
            m = dict(zip(used, z)); a, b = sub(TR[s], m), sub(TR[t], m); a, b = ID.get(a), ID.get(b)
            if a is not None and b is not None: p[f(a)] = f(b)
    while True:
        seen = {}; ch = False
        for t in range(3, T):
            k = (int(OP[t]), f(int(L[t])), f(int(R[t])))
            if k in seen:
                if f(seen[k]) != f(t): p[f(t)] = f(seen[k]); ch = True
            else: seen[k] = t
        if not ch: return np.array([f(i) for i in range(T)])
same = lambda a, b: len(np.unique(a)) == len(np.unique(b)) == len(np.unique(np.stack([a, b], 1), axis=0))
met = set(); ok = snd = 0; bad = []
for i in range(6):
    w = Made(r, met, formula if i < 4 else foreign); sort_terms(w, BYSIZE, .9)
    laws = w.laws[:12]; c = np.arange(T)
    for s, t in laws: c = close(c, instances(s, t))
    ok += same(c, slow(laws))
    w.reset(); sort_terms(w, BYSIZE, 1.); snd += same(w.cls, w.true); bad.append(round(w.known(), 4))
print('closure equals my own slow closure in', ok, 'of 6; full run reaches exactly the truth in', snd, 'of 6; known at end', bad)
# bill: own sorting. A new term must be told apart from every drawer; each comparison to its first difference; values kept
def own(w, order, target):
    depth = np.zeros(T, int); depth[:3] = w.N; bill = 0; reps = []; cls = np.arange(T); seen = set(); lookups = 0; pairlook = 0; alt = 0
    def comp(t, d):
        nonlocal bill
        if depth[t] < d: comp(L[t], d); comp(R[t], d); bill += int(d - depth[t]); depth[t] = d
    for t in order:
        if (T - len(np.unique(cls))) / w.goal >= target: break
        bill += 1; lookups += 1
        if cls[t] in seen: continue
        hit = None
        for q in reps:
            x = np.flatnonzero(w.V[q] != w.V[t]); d = int(x[0]) + 1 if len(x) else w.N; comp(t, d); comp(q, d); pairlook += d
            if not len(x): hit = q; break
        if hit is not None: cls = close(cls, instances(hit, t)); seen = set(cls[reps].tolist())
        else: reps.append(t); seen.add(cls[t])
    return bill, pairlook, lookups
r = np.random.default_rng(78); met = set()
for i in range(4):
    w = Made(r, met); res = {}
    for n, o in (('sorting', range(T)), ('random', BYSIZE), ('frozen', [t for q in __import__('json').load(open('../frozen_order.json')) for t in MEMBERS[tuple(q)]])):
        w.reset(); sort_terms(w, o, .8); res[n] = (w.bill, *own(w, o, .8))
    print('bill world.py / own bill (stops at hit) / comparisons value by value with every drawer / terms looked at', res)
