"""Reviewer: an f-solver that picks ANY optimal f-tree (g not yet posed), then solves g optimally: worst case over its choice."""
import sys; sys.argv = ["cube.py", "3"]
exec(open("cube.py").read().split("if n == 3:")[0])
fs = range(256); T = {f: Dtab([val(f, p) for p in range(NP)]) for f in fs}
def worst(f, g):
    Tf, Tg = T[f], T[g]; memo = {}
    def W(k, b):
        if (k, b) in memo: return memo[(k, b)]
        if Tf[k] == 0: r = Tg[k]
        else: r = max(1 + max(W(a, b - 1), W(c, b - 1)) for a, c in kids[k] if 1 + max(Tf[a], Tf[c]) <= b)
        memo[(k, b)] = r; return r
    return W(FULL, Tf[FULL])
cnt = 0; mx = 0; ex = None
for f in fs:
    for g in fs:
        J = Dset([f, g]); w = worst(f, g)
        if w > J:
            cnt += 1
            if w - J > mx: mx = w - J; ex = (f, g, T[f][FULL], T[g][FULL], J, w)
print("3 bits: ordered pairs where some optimal f-tree, followed by the best g-play, exceeds D(f,g):", cnt, "| largest excess", mx, "| example (f, g, D(f), D(g), D(f,g), worst):", ex, flush=True)
