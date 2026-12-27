"""medians from results/VIEWS1/big_*; a search that hit the store limit counts as 'at least this much' and is counted in brackets"""
import collections, glob, math, statistics as st
D = collections.defaultdict(dict)
for f in glob.glob("results/VIEWS1/big_*.txt"):
    L = [l.split() for l in open(f)]; L = [x for x in L if len(x) == 11]
    if L: D[int(L[0][0]), int(L[0][1]), float(L[0][3])][int(L[0][2])] = (st.median(int(x[6]) for x in L), sum(x[7] == "0" for x in L), st.median(int(x[9]) for x in L), sum(x[10] == "0" for x in L), len(L))
k = lambda g, h, e: next((q for q in range(1, g + 1) if q*h*((1 - e) + e*(q - 1)/(g - 1)) > 1), None)
for c in sorted(D):
    S = sorted(D[c]); a, b = D[c][S[0]], D[c][S[-1]]; ex = lambda i: math.log(b[i]/a[i])/math.log(S[-1]/S[0]) if len(S) > 1 else float("nan")
    print(f"parts {c[0]}, operations a part {c[1]}, exceptions {c[2]}: foretold k = {k(*c)} (both ends about {c[0]/2}); exponent {S[0]} to {S[-1]}: view {ex(0):.2f}, both ends {ex(2):.2f}, both ends/view {a[2]/a[0]:.2f} -> {b[2]/b[0]:.2f} | " + "; ".join(f"s={s}: view {D[c][s][0]:.0f} ({D[c][s][1]} cut off), both ends {D[c][s][2]:.0f} ({D[c][s][3]}), worlds {D[c][s][4]}" for s in S))
