"""A count before building: could the notes save work by saying which of a solver's own six proposed rules to try first?  Data of HOLE1 (nothing new asked).  Trying = having one worded rule turned into a program.   python3 order_room.py"""
import os, sys, json, numpy as np; H = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.join(H, "..", d) for d in ("hole", "inner", "known")]; import loop as L, hole1 as h, branch as b
J = b.J; D = b.firsts(); pl = []; none = 0
for (d, k), R in D.items():
    for v in h.V[k]:
        o = h.true(k, v, "observed"); fit = [i + 1 for i, x in enumerate(R) if L.value(x, 0) is not None and abs(L.value(x, 0)/o - 1) <= L.TOL]
        if fit: pl.append((fit[0], len(fit), len(R), k))
        else: none += 1
c = J("code2_cost"); per = c["written"]/c["rules"]; name = np.mean([x["tokens"] for x in J("lists2")])  # naming a FIRST list (draws 3 to 5; the first three draws kept no count)
first = np.array([p[0] for p in pl]); lot = np.mean([(p[2] + 1)/(p[1] + 1) for p in pl]); print("questions", len(pl) + none, "| a proposed rule fits in", len(pl), "| place of the first fitting one", {i: int((first == i).sum()) for i in range(1, 7)}, "mean", round(first.mean(), 2), "| by lot", round(lot, 2), "| best possible 1")
print(f"written tokens: naming six rules {name:.0f} a question, turning one rule into a program {per:.0f}")
n = len(pl) + none; bill = lambda t: name + per*(t*len(pl) + 6*none)/n
for w, t in (("try all six", 6), ("in an order by lot, stop at the first that fits", lot), ("in the solver's own order, stop", first.mean()), ("ideal order, stop", 1)): print(f"   {w:50s} {bill(t):7.0f} tokens a question")
print("room for ANY orderer against the solver's own order: %.1f%% of the bill; against lot %.1f%%" % (100*(1 - bill(1)/bill(first.mean())), 100*(1 - bill(1)/bill(lot))))
