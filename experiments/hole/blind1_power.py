"""BLIND1 before registering: how often could 'the inner step finds fitting notes better than shared words' be shown?  Uses HOLE1's orders of the 38 far notes; a fitting blind note is taken to stand where a note of the story's own kind stood.   python3 blind1_power.py"""
import json, os, numpy as np; R = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "results", "HOLE1", ""); J = lambda f: json.load(open(R + f + ".json")); N, O = J("far"), J("far_orders"); K = sorted({n["kind"] for n in N}); g = np.random.default_rng(6)
from scipy.stats import t as T
def behind(f, k): o = O[f][k]; own = [j for j in o if N[j]["kind"] == k]; other = [j for j in o if N[j]["kind"] != k]; p = {j: i for i, j in enumerate(o)}; return {j: np.mean([p[x] > p[j] for x in other]) for j in own}
A, B = [{k: behind(f, k) for k in K} for f in ("step 29", "words")]
for k in K: print(f"  {k:7s} step 29 {np.mean(list(A[k].values())):.2f}  words {np.mean(list(B[k].values())):.2f}")
l = np.array([np.mean(list(A[k].values())) - np.mean(list(B[k].values())) for k in K]); h = T.ppf(.975, 11)*l.std(ddof=1)/12**.5; print(f"all 12 kinds: step 29 {np.mean([np.mean(list(A[k].values())) for k in K]):.2f}, lead over words {l.mean():+.2f} +- {h:.2f}")
for n in (4, 6, 8, 10, 12):
    c = {"BEYOND WORDS": 0, "NOT BETTER": 0, "NOT SETTLED": 0}
    for _ in range(4000):
        d = []
        for k in g.choice(K, n, replace=True): j = g.choice(list(A[k])); d.append(A[k][j] - B[k][j])
        m, h = np.mean(d), T.ppf(.975, n - 1)*np.std(d, ddof=1)/n**.5; c["BEYOND WORDS" if m >= .1 and m - h > 0 else "NOT BETTER" if m + h < .1 else "NOT SETTLED"] += 1
    print(f"  {n:2d} kinds covered, one fitting note each:", {a: round(x/4000, 2) for a, x in c.items()})
