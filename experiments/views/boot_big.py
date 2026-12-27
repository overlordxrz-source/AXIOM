"""spread of the exponents from results/VIEWS1/big_*: 2,000 redraws of the worlds; medians (as registered) and means"""
import collections, glob, math, random, statistics as st
D = collections.defaultdict(dict); r = random.Random(1)
for f in glob.glob("results/VIEWS1/big_*.txt"):
    L = [l.split() for l in open(f)]; L = [x for x in L if len(x) == 11]
    if L: D[int(L[0][0]), int(L[0][1]), float(L[0][3])][int(L[0][2])] = ([int(x[6]) for x in L], [int(x[9]) for x in L])
for c in sorted(D):
    S = sorted(D[c]); a, b = S[0], S[-1]; out = []
    for i, w in ((0, "view"), (1, "both ends")):
        for f, nm in ((st.median, "medians"), (st.mean, "means")):
            e = lambda x, y: math.log(f(y)/f(x))/math.log(b/a); X, Y = D[c][a][i], D[c][b][i]; B = sorted(e(r.choices(X, k=len(X)), r.choices(Y, k=len(Y))) for _ in range(2000)); out.append(f"{w} by {nm} {e(X, Y):.2f} [{B[50]:.2f}, {B[1949]:.2f}]")
    print(c, f"s {a} to {b} ({len(D[c][b][0])} worlds):", "; ".join(out))
