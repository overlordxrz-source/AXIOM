"""Full bills, nothing left out: in a world where the vote returns no view, its probes and sums are charged and then both ends is used.
Also: only the hidden view's rows, does a number to be had beforehand (symbols a step leaves alone) or visible progress go with the saving against the best rival? python3 -B bill.py"""
import collections, glob, math, statistics as st
from read import corr
gm = lambda x: 10**st.mean(math.log10(max(v, 1)) for v in x)
K = "clean_0 places_0.1 places_0.3 places_0.5 places_0.6 places_0.7 places_0.8 places_0.9 places_0.95 ops_1 ops_3 ops_6 alltwo_0 amount_0 lock_0.5 lock_0.2 lock_0.1".split(); H = []
print("kind | symbols | both ends | exchangeability | hidden view (given) | vote right in | full bill by vote (looks + sums) | best rival / full bill | full bill by pair vote | best rival / it | theory 2: hidden view beats both rivals and vote misses > 10%?")
for k in K:
    for P in (31, 53, 101):
        try: L = [l.split() for l in open(f"results/VIEWS1/w{P}_{k}.txt")]
        except FileNotFoundError: continue
        W = {int(f[4]): f for f in L if f[0] == "W"}; V = collections.defaultdict(dict)
        for f in L:
            if f[0] == "V": V[f[5]][int(f[4])] = f
        n = len(W); two, com = gm([int(W[i][12]) for i in W]), gm([int(W[i][14]) for i in W]); hid = gm([int(V["hidden"][i][7]) for i in W]); right = sum(int(W[i][19]) for i in W); pr = sum(int(W[i][24]) for i in W)
        def cost(v, i): return int(V[v][i][7]) if i in V[v] else int(W[i][12])
        a = gm([int(W[i][20]) + float(W[i][21]) + cost("voted", i) for i in W]); b = gm([int(W[i][25]) + float(W[i][26]) + cost("paired", i) for i in W]); best = min(two, com)
        print(f"{k} | {P} | {two:.0f} | {com:.0f} | {hid:.0f} | {right}/{n} | {a:.0f} | {best/a:.2f} | {b:.0f} ({pr}/{n}) | {best/b:.2f} | {'YES' if hid < best and right < .9*n else ''}")
        H.append((P, k, math.log10(best/hid), st.mean(float(V['hidden'][i][13]) for i in W), st.mean(float(V['hidden'][i][15]) for i in W), st.mean(float(V['hidden'][i][9]) for i in W)))
for P in (31, 53):
    for nm, sel in (("all kinds", lambda k: True), ("without locks", lambda k: "lock" not in k)):
        C = [x for x in H if x[0] == P and sel(x[1])]; sv = [x[2] for x in C]; print(f"hidden view only, {P} symbols, {nm} ({len(C)} kinds), rank correlation with the saving against the best rival: left alone {corr([x[3] for x in C], sv):.2f}, visible progress {corr([x[4] for x in C], sv):.2f}, practice cost {corr([x[5] for x in C], sv):.2f}")
