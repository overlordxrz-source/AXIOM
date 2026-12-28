from lib import *
M = {"Fano": (7, rank3(7, FANO)), "AG(2,3) minus point": (8, rank3(8, MACLANE)), "AG(2,3)": (9, rank3(9, AG)), "Pappus": (9, rank3(9, PAPPUS)), "nonPappus": (9, rank3(9, NONPAPPUS)), "Vamos": (8, rank4(8, VAMOS)), "AG(3,2)": (8, rank4(8, AG32)), "F8": (8, rank4(8, F8))}
def axioms(C):
    return all(any(c & ~((a | b) & ~(1 << i)) == 0 for c in C) for a, b in itertools.combinations(C, 2) for i in range(10) if a >> i & 1 and b >> i & 1) and not any(a != b and a & b == a for a in C for b in C)
for k, (n, C) in M.items(): D = dual(C, n); print(k, n, "circuits", len(C), "circuit rules", axioms(C), "| dual circuits", len(D), axioms(D), "double dual back", sorted(dual(D, n)) == sorted(C))
print("control: Fano with one line replaced by a wrong triple", axioms(rank3(7, FANO[:-1] + [(2, 4, 6)])))
# brute-force control of leak(): dual Fano port, prices by hand
F = port(dual(M["Fano"][1], 7), 0); print("dual Fano port", [bin(x) for x in F]); W = [[int(k >> i & 1) for i in range(6)] for k in F]; print("equal weights", leak(W, 6, outside(F, 6)))
