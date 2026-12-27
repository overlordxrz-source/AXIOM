"""exponents of cost against the number of symbols, from results/VIEWS1/width_*; least squares on logs of geometric means"""
import collections, glob, math
gm = lambda x: sum(math.log10(max(v, 1)) for v in x)/len(x)
D = collections.defaultdict(dict)
for f in glob.glob("results/VIEWS1/width_*.txt"):
    L = [l.split() for l in open(f)]
    if L: g, h, s, e = int(L[0][0]), int(L[0][1]), int(L[0][2]), float(L[0][3]); D[g, h, e][s] = [gm([int(x[i]) for x in L]) for i in (6, 8, 10)] + [len(L)]
def k(g, h, e): return next((q for q in range(1, g + 1) if q*h*((1 - e) + e*(q - 1)/(g - 1)) > 1), None)
def slope(P): 
    x = [math.log10(s) for s, _ in P]; y = [v for _, v in P]; mx, my = sum(x)/len(x), sum(y)/len(y); return sum((a - mx)*(b - my) for a, b in zip(x, y))/sum((a - mx)**2 for a in x)
for c in sorted(D):
    S = sorted(D[c]); print(f"parts {c[0]}, operations a part {c[1]}, exceptions {c[2]}: foretold k = {k(*c)}; exponent of the view {slope([(s, D[c][s][2]) for s in S]):.2f}, both ends {slope([(s, D[c][s][1]) for s in S]):.2f}, memory {slope([(s, D[c][s][0]) for s in S]):.2f} | " + "; ".join(f"s={s}: view {10**D[c][s][2]:.0f}, both ends {10**D[c][s][1]:.0f}, memory {10**D[c][s][0]:.0f}, worlds {D[c][s][3]}" for s in S))
