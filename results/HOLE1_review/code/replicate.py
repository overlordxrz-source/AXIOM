"""the own note in view in the other two far arms: does it help there too?"""
import sys; sys.path.insert(0, "/Users/overlord/Projects/AXIOM/results/HOLE1_review/code"); from own_table import *
o = build(); s = lambda a, I: S(o, a, I)
for a in ("lot", "words", "inner"):
    for name, I in (("own note in view", [c for c in ALL if VIEW[c, a]]), ("not in view", [c for c in ALL if not VIEW[c, a]])):
        I = np.array(I); print(f"{a:6s} {name:16s} n={len(I)} solved {int(s(a, I).sum())}, again there {int(s('again', I).sum())}; gain over again", fmt(ci(s(a, I) - s("again", I), K[I])), "by kind", {k: (int(s(a, I[K[I]==k]).sum()), int(s("again", I[K[I]==k]).sum()), int((K[I]==k).sum())) for k in sorted(set(K[I]))})
# pooled lot + words with own note against again
R_ = [(c, a) for c in ALL for a in ("lot", "words") if VIEW[c, a]]; d = np.array([S(o, a, [c])[0] - S(o, "again", [c])[0] for c, a in R_]); g = np.array([K[c] for c, a in R_]); print("lot and words with the own note, together, less again:", len(R_), fmt(ci(d, g)))
R0 = [(c, a) for c in ALL for a in ("lot", "words") if not VIEW[c, a]]; d0 = np.array([S(o, a, [c])[0] - S(o, "again", [c])[0] for c, a in R0]); print("lot and words without it, less again:", len(R0), fmt(ci(d0, np.array([K[c] for c, a in R0]))))
# cases of the 41 where words or lot has the note: same case, same note, other company
for a in ("words", "lot"):
    I = np.array([c for c in IN if VIEW[c, a]]); print(f"both inner and {a} have the own note: n={len(I)} inner {int(s('inner', I).sum())} {a} {int(s(a, I).sum())} again {int(s('again', I).sum())}", {k: (int(s("inner", I[KV[I]==k]).sum()), int(s(a, I[KV[I]==k]).sum()), int(s("again", I[KV[I]==k]).sum()), int((KV[I]==k).sum())) for k in sorted(set(KV[I]))})
# sibling notes in view
n = lambda c, p, i: sum(FAR[j]["kind"] == C[c]["kind"] for j in p["shelf"][i]); q = {}
for p in P.values():
    if p["arm"] in ("inner", "lot", "words"):
        for i, c in enumerate(p["cases"]): q[c, p["arm"]] = n(c, p, i)
print("notes of the same story (own and siblings) among the six, in the 41:", {a: round(np.mean([q[c, a] for c in IN]), 2) for a in ("inner", "lot", "words")})
