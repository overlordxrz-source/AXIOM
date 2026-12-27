import sys; sys.path.insert(0, "/Users/overlord/Projects/AXIOM/results/HOLE1_review/code"); from own_table import *
import itertools
o = build(); I = np.array(IN); s = lambda a, J_: S(o, a, J_)
for name, drop in (("walk and news (note nearly in the rule's words)", ("walk", "news")), ("walk, news, fund", ("walk", "news", "fund")), ("news and order", ("news", "order"))):
    Z = np.array([c for c in I if K[c] not in drop]); print("without", name, len(Z), {a: int(s(a, Z).sum()) for a in ARMS[:5]}, "gain", fmt(ci(s("inner", Z) - s("again", Z), K[Z])), "over lot", fmt(ci(s("inner", Z) - s("lot", Z), K[Z])))
n1 = n2 = 0; u = sorted(set(K[I]))
for a, b in itertools.combinations(u, 2): Z = np.array([c for c in I if K[c] not in (a, b)]); x = ci(s("inner", Z) - s("again", Z), K[Z]); y = ci(s("inner", Z) - s("lot", Z), K[Z]); n1 += x[1] > 0; n2 += y[1] > 0 and y[0] >= .1 and x[1] > 0
print(f"any two kinds left out ({len(u)*(len(u)-1)//2} pairs): lower end over again stays above 0 in {n1}, label YES stays in {n2}")
m = 0
for a in u: Z = np.array([c for c in I if K[c] != a]); x = ci(s("inner", Z) - s("again", Z), K[Z]); y = ci(s("inner", Z) - s("lot", Z), K[Z]); ok = x[0] >= .15 and x[1] > 0 and y[0] >= .10 and y[1] > 0; m += ok; print("  without", a, "label YES" if ok else "label not YES", fmt(x), fmt(y))
print("label YES stays when one kind is left out:", m, "of", len(u))
# one answer turned over
m = t = 0
for c in I:
    if o[c, "inner"][0] == "solved" and o[c, "lot"][0] != "solved": d = s("inner", I) - s("lot", I); d[list(I).index(c)] -= 1; t += 1; m += ci(d, K[I])[1] > 0
print("one solved inner case taken as unsolved: lower end over lot still above 0 in", m, "of", t)
m = t = 0
for c in I:
    if o[c, "inner"][0] == "solved" and o[c, "again"][0] != "solved": d = s("inner", I) - s("again", I); d[list(I).index(c)] -= 1; t += 1; m += ci(d, K[I])[1] > 0
print("   the same over again:", m, "of", t)
