"""How often the limits of HOLE1 are met. 77 cases as they are; a rule that failed in many first lists is hard for the solver alone; a note helps only where the own note is in view (or, in one scenario, any six notes help)"""
import json, os, numpy as np; from scipy.stats import t as T; g = np.random.default_rng(3); R = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "results", "HOLE1", "")
def ci(d, k):
    n = np.bincount(k, minlength=12); m = d.mean(); s = np.bincount(k, d - m, 12); u = (n > 0).sum(); se = (u/(u - 1)*(s**2).sum())**.5/len(d); q = T.ppf(.975, u - 1); return m, m - q*se, m + q*se
LABELS = ("YES", "ANY FAR NOTES", "HELPS, CAUSE NOT SEPARATED", "NO", "NOT SETTLED")
def verdict(again, inner, lot, k):
    a, b, c = ci(inner - again, k), ci(inner - lot, k), ci(lot - again, k)
    if a[0] >= .15 and a[1] > 0: return "YES" if b[0] >= .10 and b[1] > 0 else "ANY FAR NOTES" if c[0] >= .15 and c[1] > 0 else "HELPS, CAUSE NOT SEPARATED"
    return "NO" if a[2] < .15 else "NOT SETTLED"
def pattern():
    J = lambda n: json.load(open(R + n + ".json")); C, P, N = J("cases"), J("calls"), J("far"); kinds = sorted({c["kind"] for c in C}); v = {a: np.zeros(len(C), bool) for a in ("inner", "lot")}
    for p in P:
        if p["arm"] in v:
            for c, s in zip(p["cases"], p["shelf"]): v[p["arm"]][c] = any((N[j]["kind"], N[j]["version"]) == (C[c]["kind"], C[c]["version"]) for j in s)
    fails = [sum((d["kind"], d["version"]) == (c["kind"], c["version"]) for d in C) for c in C]; return np.array([kinds.index(c["kind"]) for c in C]), np.array([(6 - f + .5)/7 for f in fails]), v
def one(u, anyway, k, base, v):
    e = g.normal(0, .7, 12)[k]; f = lambda up: (g.random(len(k)) < 1/(1 + np.exp(-(np.log((q := 1 - (1 - base)*(1 - up))/(1 - q)) + e + g.normal(0, .4, 12)[k])))).astype(float); a, i, l = f(0*base), f(np.where(v["inner"], u, 0) if not anyway else u + 0*base), f(np.where(v["lot"], u, 0) if not anyway else u + 0*base); w = v["inner"]; z = ci((i - a)[w], k[w]); return verdict(a[w], i[w], l[w], k[w]), verdict(a, i, l, k), i.mean() - a.mean()
if __name__ == "__main__":
    k, base, v = pattern(); print("mean chance alone", round(base.mean(), 2), "| own note in view: inner", v["inner"].sum(), "lot", v["lot"].sum())
    for name, u, w in (("nothing helps", 0, 0), ("own note is used 1 time in 4", .25, 0), ("own note is used every other time", .5, 0), ("own note is used 3 times in 4", .75, 0), ("own note is used nearly always", .95, 0), ("any six far notes help", .3, 1)):
        q = [one(u, w, k, base, v) for _ in range(1500)]; print(f"{name:34s} inner less again {np.mean([x[2] for x in q]):+.2f} |", *(f"\n     {t}: " + ", ".join(f"{l} {np.mean([x[j] == l for x in q]):.2f}" for l in LABELS) for j, t in enumerate(("question 1, own note in view (41)", "question 2, whole loop (77)    "))))
