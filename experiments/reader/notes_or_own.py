"""A count before building: is a far note a better next try than the solver's own next idea?  HOLE1's data, nothing new asked.   python3 notes_or_own.py
A note counts as a hit if it tells exactly the missing rule AND the solver carries it over without a slip (kindest case for notes)."""
import os, sys, json, numpy as np; H = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.join(H, "..", d) for d in ("hole", "inner", "known")]; import loop as L, hole1 as h, branch as b
J = b.J; D = b.firsts(); V = h.V; N = J("far"); O = J("far_orders"); own = np.zeros(6); n = 0; hard = []
for (d, k), R in D.items():
    for v in V[k]:
        n += 1; o = h.true(k, v, "observed"); f = [i for i, x in enumerate(R) if L.value(x, 0) is not None and abs(L.value(x, 0)/o - 1) <= L.TOL]
        if f: own[f[0]] += 1
        else: hard.append((k, v))
name = np.mean([x["tokens"] for x in J("lists2")]); c = J("code2_cost"); per = c["written"]/c["rules"]; pr = lambda p: " ".join(f"{100*x:4.0f}" for x in p)
print(f"own first list: {name:.0f} written tokens to name six rules, {per:.0f} to turn one into a program; bill with stopping {name + per*((own @ np.arange(1, 7)) + 6*len(hard))/n:.0f} a question, {own.sum()/n:.2f} solved or wrongly accepted")
print("chance in 100 that the 1st, 2nd ... try hits"); print("   own idea, all questions                    ", pr(own/n))
place = lambda o, k, v: next(i for i, j in enumerate(o[k]) if (N[j]["kind"], N[j]["version"]) == (k, v))
allq = [(k, v) for k in V for v in V[k]]
for w, q in (("all 38 rules", allq), (f"the {len(hard)} questions where the own list failed", hard)):
    for f in O: p = np.bincount([place(O[f], k, v) for k, v in q], minlength=38)/len(q); print(f"   note by {f:8s} {w:45s}", pr(p[:12]), f"| among 6: {p[:6].sum():.2f}, among 12: {p[:12].sum():.2f}")
out = {(x["case"], x["arm"]): x["out"] for x in J("outcomes")}; C = J("cases"); ag = np.mean([out[i, "again"] == "solved" for i in range(len(C))]); X = J("raw"); P = {p["id"]: p for p in J("calls")}; t = np.mean([x["tokens"]/len(P[x["id"]]["cases"]) for x in X if x["id"].startswith("again")])
p = np.bincount([place(O["step 29"], *q) for q in hard], minlength=38)/len(hard); cum = p.cumsum(); left = lambda m: sum(1 - (cum[i - 1] if i else 0) for i in range(m))
print(f"after the own list has failed: asking again {t:.0f} tokens for naming + up to 6 programs, solves {ag:.2f}: at most {(t + 6*per)/ag:.0f} tokens for each solved")
for m in (6, 12, 38):
    a = left(m); print(f"   going down {m:2d} notes, stop at the hit: {a:.1f} notes tried, hits {cum[m - 1]:.2f}; carrying one note over may cost at most {((t + 6*per)/ag*cum[m - 1])/a - per:.0f} tokens for the notes to be the cheaper way (kindest case), {((t + 6*per)/ag*cum[m - 1]*.6)/a - per:.0f} if 6 in 10 are carried over rightly")
lot = 8709  # tokens a solved question, six notes by lot (link_bill.py)
for m in (6, 12): print(f"   against six notes by LOT instead of asking again, {m:2d} notes: at most {lot*cum[m - 1]/left(m) - per:.0f} tokens (kindest case), {lot*cum[m - 1]*.6/left(m) - per:.0f} if 6 in 10 are carried over rightly")
