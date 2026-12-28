"""Reviewer: re-check the 4-bit no-saving examples and the online example with the assignment-memo minimax (mm.py core)."""
exec(open("mm.py").read().split("B3 = ")[0])
import itertools
def tt(f, n):
    return lambda t: frozenset([f >> sum(b << (n - 1 - i) for i, b in enumerate(t)) & 1])
B4 = list(itertools.product((0, 1), repeat=4)); B3 = list(itertools.product((0, 1), repeat=3))
for f, g in ((255, 975), (255, 267), (15, 4539)):
    F, G = tt(f, 4), tt(g, 4)
    print("4-bit pair", (f, g), ": D(f), D(g), D(f,g) =", make(B4, [F])[0], make(B4, [G])[0], make(B4, [F, G])[0],
          "| relevant bits", [sorted(v for v in range(4) if any(F(t) != F(t[:v] + (1 - t[v],) + t[v + 1:]) for t in B4)) for F in (F, G)], flush=True)
f, g = tt(3, 3), tt(68, 3)
print("online example f = ~a & ~b, g = b & ~c: D(f), D(g), D(f,g) =", make(B3, [f])[0], make(B3, [g])[0], make(B3, [f, g])[0])
print("  truth checks:", all(f(t) == frozenset([int(t[0] == 0 and t[1] == 0)]) for t in B3), all(g(t) == frozenset([int(t[1] == 1 and t[2] == 0)]) for t in B3))
