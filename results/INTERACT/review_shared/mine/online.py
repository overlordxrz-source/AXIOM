"""Reviewer: does the joint saving need both questions known before the first inspection?  On 3 free bits, for every
ordered pair: J = D(f,g); Sf = best over OPTIMAL f-trees (depth D(f)) of max over leaves (depth + D(g | leaf)).
J < Sf means: whoever solves f optimally first, before g is posed, cannot reach the joint cost."""
import sys; sys.argv = ["cube.py", "3"]
exec(open("cube.py").read().split("if n == 3:")[0])
INF = 99
fs = range(256); T = {f: Dtab([val(f, p) for p in range(NP)]) for f in fs}
def seq(f, g):
    Tf, Tg = T[f], T[g]; memo = {}
    def F(k, b):
        if (k, b) in memo: return memo[(k, b)]
        if Tf[k] == 0: r = Tg[k]
        elif b == 0: r = INF
        else: r = min(1 + max(F(a, b - 1), F(c, b - 1)) for a, c in kids[k])
        memo[(k, b)] = r; return r
    return F(FULL, Tf[FULL])
lose_f = both = 0; ex = None; worst = 0
for f in fs:
    for g in fs:
        J = Dset([f, g]); a = seq(f, g); b = seq(g, f)
        lose_f += J < a
        if J < a and J < b:
            both += 1; ex = ex or (f, g, T[f][FULL], T[g][FULL], J, a, b)
        worst = max(worst, a - J)
print("3 bits, 65,536 ordered pairs: solving f optimally first (g unknown) cannot reach D(f,g) in", lose_f,
      "| neither question solved optimally first reaches it in", both, "| first such (f, g, D(f), D(g), D(f,g), Sf, Sg):", ex, "| largest loss", worst, flush=True)
