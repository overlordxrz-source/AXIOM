"""Reviewer's own finite-world checks (independent of detour.py).
Generic adaptive minimax over explicit instance sets (bitmask of instance indices).
Questions are tuples of values per instance. Deadline cost E: first question must be settled within budget on every branch."""
import itertools, sys
from functools import lru_cache
INF = 10**6

class World:
    def __init__(self, insts):
        self.I = insts; self.n = len(insts[0]); self.N = len(insts)
        self.full = (1 << self.N) - 1
        # for each entry e and value v: mask of instances with inst[e]==v
        self.parts = []
        for e in range(self.n):
            d = {}
            for k, x in enumerate(insts): d[x[e]] = d.get(x[e], 0) | (1 << k)
            self.parts.append(list(d.values()))
        self.memo = {}
    def const(self, S, q):
        vals = set(); k = 0; s = S
        while s:
            low = s & -s; k = low.bit_length() - 1; vals.add(q[k]); s ^= low
            if len(vals) > 1: return False
        return True
    def splits(self, S):
        for e in range(self.n):
            ch = [S & m for m in self.parts[e] if S & m]
            if len(ch) > 1: yield ch
    def D(self, S, qs):
        key = ('D', S, qs)
        if key in self.memo: return self.memo[key]
        if all(self.const(S, q) for q in qs): v = 0
        else: v = min(1 + max(self.D(c, qs) for c in ch) for ch in self.splits(S))
        self.memo[key] = v; return v
    def E(self, S, budget, first, second):
        key = ('E', S, budget, first, second)
        if key in self.memo: return self.memo[key]
        if self.const(S, first): v = self.D(S, (second,))
        elif budget == 0: v = INF
        else: v = min((1 + max(self.E(c, budget - 1, first, second) for c in ch) for ch in self.splits(S)), default=INF)
        self.memo[key] = v; return v
    def costs(self, f, g):
        A = self.D(self.full, (f,)); B = self.D(self.full, (g,)); C = self.D(self.full, (f, g))
        return A, B, C, self.E(self.full, A, f, g), self.E(self.full, B, g, f)

def main():
    out = []
    p = lambda *a: (print(*a, flush=True), out.append(' '.join(map(str, a))))
    cube3 = list(itertools.product((0, 1), repeat=3)); W = World(cube3)
    sw = tuple(a if c else b for a, b, c in cube3); ga = tuple(a for a, b, c in cube3)
    p("switch F=(c?a:b) G=a  A B C E_F E_G:", W.costs(sw, ga))
    tied = [(b, c, b & c) for b, c in itertools.product((0, 1), repeat=2)]; Wt = World(tied)
    p("tied AND-OR F=d G=b|c:", Wt.costs(tuple(d for b, c, d in tied), tuple(b | c for b, c, d in tied)))
    # control: same target
    p("control F=G=d:", Wt.costs(tuple(d for b, c, d in tied), tuple(d for b, c, d in tied)))
    for a in (1, 2, 3):
        blocks = [(b, c, b & c) for b, c in itertools.product((0, 1), repeat=2)]
        insts = [sum(bl, ()) for bl in itertools.product(blocks, repeat=a)]
        Wa = World(insts)
        F = tuple(tuple(x[3 * k + 2] for k in range(a)) for x in insts)
        G = tuple(tuple(x[3 * k] | x[3 * k + 1] for k in range(a)) for x in insts)
        A, B, C, EF, EG = Wa.costs(F, G)
        p(f"AND-OR blocks a={a}: A B C E_F E_G = {(A, B, C, EF, EG)}; P_F = {EF - C} (claim 3a-2a = {a}); P_G = {EG - C}")
    # the note's 4-bit pair, note's indexing itertools.product((0,1),repeat=4)
    cube4 = list(itertools.product((0, 1), repeat=4)); W4 = World(cube4)
    f4 = (1, 1, 1, 1, 0, 0, 0, 1, 1, 0, 1, 0, 1, 0, 0, 0); g4 = (1, 1, 0, 1, 1, 1, 0, 1, 1, 0, 0, 0, 1, 0, 0, 0)
    p("note's 4-bit pair A B C E_F E_G:", W4.costs(f4, g4), "(note: 3 2 3 3 4)")
    # lemma D(a & phi) = 1 + D(phi) fails with a promise tying a to x: a = x
    Wp = World([(0, 0), (1, 1)])  # entries (a, x), promise a = x
    p("lemma with promise a=x, phi=x: D(a&phi) =", Wp.D(Wp.full, ((0, 1),)), " 1 + D(phi) =", 1 + Wp.D(Wp.full, ((0, 1),)))
    open('/Users/overlord/Projects/AXIOM/scratch/review_detour/finite.log', 'w').write('\n'.join(out) + '\n')

if __name__ == '__main__':
    main()
