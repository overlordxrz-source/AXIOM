"""Reviewer's own minimax (independent of shared_work.py): state = partial assignment (tuple, None = unread),
memo on the assignment; a task maps an instance to the SET of valid answers (relations allowed); a node is settled when
the valid-answer sets of all consistent instances have a common element. Fixed-order cost N = least |S| whose every
assignment (consistent) is settled."""
import itertools
from fractions import Fraction
from functools import lru_cache

def make(insts, tasks):
    n = len(insts[0])
    def valid(i):  # joint task: tuple of answers, valid iff each component valid
        return [t(insts[i]) for t in tasks]
    V = [valid(i) for i in range(len(insts))]
    def settled(cons):
        return all(frozenset.intersection(*[V[i][j] for i in cons]) for j in range(len(tasks)))
    @lru_cache(maxsize=None)
    def D(asg):
        cons = [i for i in range(len(insts)) if all(a is None or insts[i][e] == a for e, a in enumerate(asg))]
        if settled(cons): return 0
        best = 10 ** 9
        for e in range(n):
            if asg[e] is not None: continue
            vals = sorted({insts[i][e] for i in cons})
            if len(vals) < 2: continue
            w = max(D(asg[:e] + (v,) + asg[e + 1:]) for v in vals)
            best = min(best, 1 + w)
        return best
    def N():
        for size in range(n + 1):
            for S in itertools.combinations(range(n), size):
                groups = {}
                for i in range(len(insts)): groups.setdefault(tuple(insts[i][e] for e in S), []).append(i)
                if all(settled(g) for g in groups.values()): return size, S
    return D((None,) * n), N

def fn(f):  # a one-answer task from a function
    return lambda t: frozenset([f(t)])

B3 = list(itertools.product((0, 1), repeat=3))
def run(name, insts, tasks, expect=None):
    d, N = make(insts, tasks)
    out = (d, N()[0])
    print(f"{name}: D = {d}, fixed-order N = {out[1]}" + (f"   expected D {expect}" if expect is not None else ""), flush=True)
    return d

# 26(b)
f = fn(lambda t: 1 - t[0]); g = fn(lambda t: (1 - t[0]) if t[2] else (1 - t[1]))
run("26b f=~a", B3, [f], 1); run("26b g=c?~a:~b", B3, [g], 2); run("26b (f,g)", B3, [f, g], 3)
# 26(d)
f = fn(lambda t: t[0] & t[2]); g = fn(lambda t: (1 - t[0]) & (1 - t[1])); h = fn(lambda t: (1 - t[1]) | t[2])
for nm, T, e in (("g", [g], 2), ("f,g", [f, g], 2), ("g,h", [g, h], 2), ("f,g,h", [f, g, h], 3)): run("26d " + nm, B3, T, e)
# 28(d)
f = fn(lambda t: 1 - t[0]); g = fn(lambda t: t[2] if t[1] else 1 - t[0]); h = fn(lambda t: t[2])
for nm, T, e in (("f", [f], 1), ("g", [g], 2), ("h", [h], 1), ("f,g", [f, g], 3), ("g,h", [g, h], 3), ("f,h", [f, h], 2), ("f,g,h", [f, g, h], 3)):
    run("28d " + nm, B3, T, e)
# 28(c) k = 3, n = 2 (and control)
for tied in (True, False):
    k, nb = 3, 2
    insts = [t for t in itertools.product((0, 1), repeat=k * nb) if not tied or all(sum(t[b * nb + j] for b in range(k)) % 2 == 0 for j in range(nb))]
    blk = lambda b: fn(lambda t, b=b: t[b * nb:(b + 1) * nb])
    for G in [(0,), (1,), (2,), (0, 1), (0, 2), (1, 2), (0, 1, 2)]:
        run(f"28c {'tied' if tied else 'free'} blocks {G}", insts, [blk(b) for b in G])
# Astra's open remark: mux
mux = fn(lambda t: t[2] if t[0] else t[1])
run("mux alone", B3, [mux], 2); run("mux, mux", B3, [mux, mux], 2)
run("mux, a&c", B3, [mux, fn(lambda t: t[0] & t[2])], 2); run("a&c alone", B3, [fn(lambda t: t[0] & t[2])], 2)
# relations: 'tell a or tell b' (two least settling sets); fixed-order hidden group saving
B2 = list(itertools.product((0, 1), repeat=2))
orab = lambda t: frozenset([("a", t[0]), ("b", t[1])])
d, N = make(B2, [orab]); print("relation 'tell a or tell b': D =", d, "N =", N())
B5 = list(itertools.product((0, 1), repeat=5))  # entries x1 x2 x3 a b
tell = lambda i: (lambda t: frozenset([("x", t[i]), ("ab", t[3], t[4])]))
for G in [(0,), (0, 1), (0, 2), (1, 2), (0, 1, 2)]:
    d, N = make(B5, [tell(i) for i in G]); print("relations 'tell x_i or tell (a,b)'", G, ": D =", d, " N =", N(), flush=True)
