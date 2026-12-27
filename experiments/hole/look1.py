"""HOLE1, looked at after the registered reading (nothing here decides): by kind, one kind left out, other tolerances, own note in view within the same case, what the solving rules say"""
import sys, collections, numpy as np; import branch as b, loop as L, hole1 as h, power as W
P, C, D, X = b.J("calls"), b.J("cases"), b.J("code2"), {x["id"]: x for x in b.J("raw") if b.usable(x)}; K = np.array([list(h.F).index(c["kind"]) for c in C]); kinds = list(h.F)
def tab(tol):
    by, o = {}, {}
    for q, x in D.items():
        if "|" in q: a, i, n = q.split("|"); by.setdefault((a, int(i)), []).append((int(n), x))
    for p in P:
        for i, c in enumerate(p["cases"]): o[c, p["arm"]] = L.settle([x for _, x in sorted(by.get((p["id"], i), []), key=lambda z: z[0])], C[c]["kind"], C[c]["version"], tol)
    return o
o = tab(L.TOL); own = {(c, p["arm"]): b.ownnote(C[c], p["arm"]) in s for p in P if p["shelf"][0] for c, s in zip(p["cases"], p["shelf"])}; far = ("inner", "lot", "words"); s = lambda c, a, o=o: float(o[c, a][0] == "solved"); f = lambda v: f"{v[0]:+.2f} [{v[1]:+.2f}, {v[2]:+.2f}]"
I = [c for c in range(len(C)) if own[c, "inner"]]; d = lambda a, e, I, o=o: np.array([s(c, a, o) - s(c, e, o) for c in I])
print("cases with the own far note in view (inner), by kind and version: again, own, inner, lot, words")
for v in sorted({(C[c]["kind"], C[c]["version"]) for c in I}): q = [c for c in I if (C[c]["kind"], C[c]["version"]) == v]; print(f"  {v[0]:7s}{v[1]:32s} n={len(q)}", [int(sum(s(c, a) for c in q)) for a in b.ARMS[:5]], "wrong", [int(sum(o[c, a][0] == "wrong" for c in q)) for a in b.ARMS[:5]])
print("one kind left out, inner less again | inner less lot:"); [print(f"   without {kinds[k]:7s}", f(W.ci(d("inner", "again", J), K[J])), "|", f(W.ci(d("inner", "lot", J), K[J]))) for k in sorted(set(K[I])) for J in [np.array([c for c in I if K[c] != k])]]
for tol in (.01, .02, .03):
    q = tab(tol); 
    if tol <= L.TOL: print(f"tolerance {tol:.0%}, in view: inner less again {f(W.ci(d('inner', 'again', I, q), K[I]))}, inner less lot {f(W.ci(d('inner', 'lot', I, q), K[I]))}")
Y, Z, G, A = [], [], [], []
for c in range(len(C)):
    for a in far: Y.append(s(c, a)); Z.append(float(own[c, a])); G.append(c); A.append(far.index(a))
Y, Z, G, A = map(np.array, (Y, Z, G, A)); 
def within(v): v = v - np.array([v[G == g].mean() for g in G]); return v
B = np.column_stack([within(Z), within((A == 0)*1.), within((A == 1)*1.)]); y = within(Y); w = np.linalg.lstsq(B, y, rcond=None)[0]; e = y - B @ w; M = np.linalg.inv(B.T @ B); kk = K[G]; S = sum(np.outer(B[kk == k].T @ e[kk == k], B[kk == k].T @ e[kk == k]) for k in set(kk)); se = (M @ S @ M*12/11)**.5 if False else np.sqrt(np.diag(M @ S @ M)*12/11)
print(f"same case, three far shelves, own note in view or not: {w[0]:+.2f} +- {2.2*se[0]:.2f}; shelf itself (inner, lot against words, own note held fixed): {w[1]:+.2f} +- {2.2*se[1]:.2f}, {w[2]:+.2f} +- {2.2*se[2]:.2f}")
r = np.random.default_rng(0); T = (d("inner", "again", I).mean(), d("inner", "lot", I).mean()); u = sorted(set(K[I])); flip = []
for _ in range(20000): g = {k: r.choice((-1, 1)) for k in u}; q = np.array([g[K[c]] for c in I]); flip.append(((d("inner", "again", I)*q).mean() if False else 0))
da, dl = d("inner", "again", I), d("inner", "lot", I); sg = lambda dd: np.mean([(dd*np.array([dict(zip(u, t))[K[c]] for c in I])).mean() >= dd.mean() - 1e-9 for t in __import__("itertools").product((-1, 1), repeat=len(u))]); print("signs of whole kinds turned at random, share at least as large: less again", round(float(sg(da)), 3), "less lot", round(float(sg(dl)), 3))
if "rules" in sys.argv:
    for c in I:
        if o[c, "inner"][0] == "solved" and o[c, "again"][0] != "solved": print(f"[{C[c]['kind']} | {C[c]['version']}] {o[c, 'inner'][1]['text'][:260]}")
bad = [k for k, x in D.items() if k.startswith("exact") and (L.value(x, 0) is None or L.value(x, 1) is None)]; print("exact control not met:", [(k, D[k]["status"], D[k]["missing"][:200]) for k in D if k.startswith("exact") and not any(L.value(D[k], 0) is not None and L.value(D[k], 1) is not None and all(abs(L.value(D[k], w)/h.true(D[k]["kind"], v, z) - 1) < .015 for w, z in ((0, "observed"), (1, "asked"))) for v in h.V[D[k]["kind"]])])
