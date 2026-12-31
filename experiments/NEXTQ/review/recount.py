"""Review: verdicts from test.json with own code, resampling, leaving fields out."""
import json, os, numpy as np
D = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../../results/NEXTQ/test.json"))); c = D["cols"]; F = list(D["res"]); P = {f: np.array(D["res"][f], float) for f in F}
X = {f: 100 * (P[f][:, 1:] / P[f][:, :1] - 1) for f in F}; I = {k: i for i, k in enumerate(c)}
def stats(M):  # M fields x cols means
    b = M[:, [I["decides"], I["tells"], I["sum"]]].min(1); far, own, none = M[:, I["far fields"]], M[:, I["own field"]], M[:, I["no field"]]
    return dict(C1=np.mean(1 - M[:, I["sum"]] / M[:, I["lot"]] >= .8) * 10, C2n=np.mean(far < b) * 10, C2r=far.mean() / b.mean(), C3=(b.mean() - far.mean()) / (b.mean() - own.mean()), C4=(b.mean() - none.mean()) / (b.mean() - far.mean()), sumratio=far.mean() / M[:, I["sum"]].mean())
M = np.array([np.nanmean(X[f], 0) for f in F]); s = stats(M); print({k: round(float(v), 4) for k, v in s.items()}); print("below best anywhere?", min(np.nanmin(x) for x in X.values()))
for f, m in zip(F, M): print(f"{f:11}", np.round(m, 3), "problems", len(X[f]), "best<1.2:", (P[f][:, 0] < 1.2).sum())
print("leave one field out: C2 ratio, C3, C4")
for i, f in enumerate(F): t = stats(np.delete(M, i, 0)); print(f"  without {f:11}", *(f"{t[k]:.2f}" for k in ("C2r", "C3", "C4")))
b = M[:, [1, 2, 3]].min(1); print("per field C3", {f: round(float((b[i] - M[i, 6]) / (b[i] - M[i, 9])), 2) for i, f in enumerate(F)}); print("per field C4", {f: round(float((b[i] - M[i, 7]) / (b[i] - M[i, 6])), 2) for i, f in enumerate(F)})
g = M[:, 6] - M[:, 9]; print("share of the gap far-own by field", {f: round(float(v), 2) for f, v in zip(F, g / g.sum())})
r = np.random.default_rng(5)
for name, both in (("problems only", 0), ("fields and problems", 1)):
    Z = []
    for _ in range(5000):
        ix = r.integers(0, 10, 10) if both else range(10); Z.append(stats(np.array([np.nanmean(X[F[i]][r.integers(0, 100, 100)], 0) for i in ix])))
    q = lambda k: np.round(np.nanpercentile([z[k] for z in Z], [2.5, 50, 97.5]), 2)
    p = lambda f: round(float(np.mean([f(z) for z in Z])), 3)
    print(name, {k: q(k).tolist() for k in s}, "| holds: C1", p(lambda z: z["C1"] > 7.9), "C2", p(lambda z: z["C2n"] > 7.9 and z["C2r"] <= 2 / 3), "C3", p(lambda z: z["C3"] >= .75), "| C4 >=.75", p(lambda z: z["C4"] >= .75), "<=.25", p(lambda z: z["C4"] <= .25))
