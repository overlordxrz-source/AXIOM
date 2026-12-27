"""own recomputation of the main table; no import from the repository"""
import json, re, collections, numpy as np
from scipy.stats import t as T
R = "/Users/overlord/Projects/AXIOM/results/HOLE1/"
J = lambda n: json.load(open(R + n + ".json"))
SC = dict(row=3000, queue=20, cut=90, merge=2000, news=5000, stock=40, order=50, land=3, walk=10, fund=80, tank=60, offers=500)
H = {h["kind"]: h for t in (0, 1) for h in J(f"holes{t}")}
def true(k, v, s): return H[k]["numbers"][v][s] * SC[k]
C, P, D, RAW, FAR, NEAR = J("cases"), {p["id"]: p for p in J("calls")}, J("code2"), {x["id"]: x for x in J("raw")}, J("far"), J("notes")
ARMS = ["again", "own", "inner", "lot", "words", "near", "untrue"]
def myrules(t, n):
    """own reader: split at heading lines D<i>, then numbered items (with their continuation lines)"""
    out = {i: [] for i in range(1, n + 1)}; cur = None
    for l in (t or "").split("\n"):
        s = l.strip().strip("*#` ").strip()
        m = re.fullmatch(r"(?:D|DESCRIPTION)?\s*(\d+)\W*", s, re.I)
        if m and not re.match(r"^\d+[.)]\s", s): cur = int(m[1]); continue
        m = re.match(r"^\**(\d+)[.)]\**\s+(.*)$", l.strip())
        if m and cur in out: out[cur].append(m[2].strip()); continue
        if s and cur in out and out[cur]: out[cur][-1] += " ⏎ " + s
    return out
def val(x, w):
    g = (x.get("gives") or [None, None])[w]
    return g[0] if isinstance(g, list) else None
def settle(rs, k, v, tol=.015, right=.05, how="closest"):
    o, a = true(k, v, "observed"), true(k, v, "asked"); q = [(abs(val(x, 0)/o - 1), i) for i, x in enumerate(rs) if val(x, 0) is not None]; q = [z for z in q if z[0] <= tol]
    if not q: return "none", None
    if how == "any": w = [i for _, i in q if val(rs[i], 1) is not None and abs(val(rs[i], 1)/a - 1) <= right]; return ("solved", w[0]) if w else ("wrong", min(q)[1])
    if how == "first": i = min(i for _, i in q)
    else: i = min(q)[1]
    y = val(rs[i], 1); return ("solved" if y is not None and abs(y/a - 1) <= right else "wrong"), i
def build(tol=.015, right=.05, how="closest"):
    o = {}
    for pid, p in P.items():
        for i, c in enumerate(p["cases"]):
            rs = [D[k] for k in (f"{pid}|{i}|{n}" for n in range(1, 7)) if k in D]
            o[c, p["arm"]] = settle(rs, C[c]["kind"], C[c]["version"], tol, right, how) + (pid, i)
    return o
def ownnote(c, arm): N = NEAR if arm in ("near", "untrue") else FAR; return [j for j, n in enumerate(N) if (n["kind"], n["version"]) == (C[c]["kind"], C[c]["version"])][0]
VIEW = {}
for p in P.values():
    for c, s in zip(p["cases"], p["shelf"]): VIEW[c, p["arm"]] = bool(s) and ownnote(c, p["arm"]) in s
def ci(d, g):
    d = np.asarray(d, float); g = np.asarray(g); u = sorted(set(g)); m = d.mean(); s = np.array([(d[g == k] - m).sum() for k in u]); n = len(u); se = np.sqrt(n/(n-1)*(s**2).sum())/len(d); q = T.ppf(.975, n-1); return m, m - q*se, m + q*se
S = lambda o, a, I: np.array([o[c, a][0] == "solved" for c in I], float)
K = np.array([c["kind"] for c in C]); KV = np.array([c["kind"] + "|" + c["version"] for c in C]); DR = np.array([c["draw"] for c in C])
IN = [c for c in range(len(C)) if VIEW[c, "inner"]]; OUT = [c for c in range(len(C)) if not VIEW[c, "inner"]]; ALL = list(range(len(C)))
fmt = lambda v: "%+.3f [%+.3f, %+.3f]" % tuple(v)
if __name__ == "__main__":
    # reader
    diff = []; n = 0; cont = 0; over = 0
    for pid, p in P.items():
        r = myrules(RAW[pid]["answer"], len(p["cases"]))
        for i in range(len(p["cases"])):
            mine = r[i+1]; theirs = [D[k]["text"] for k in (f"{pid}|{i}|{q}" for q in range(1, 7)) if k in D]; n += len(theirs); over += max(0, len(mine) - 6)
            for a, b in zip(mine, theirs):
                if a.split(" ⏎ ")[0].strip() != b.strip(): diff.append((pid, i, a[:80], b[:80]))
                if " ⏎ " in a: cont += 1
            if len(mine[:6]) != len(theirs): diff.append((pid, i, "number of rules", len(mine), len(theirs)))
    print("rules", n, "reader differences", len(diff), diff[:6], "| rules with continuation lines", cont, "| rules beyond six", over)
    o = build(); print("own note in view (inner)", len(IN), "not", len(OUT), "| lot", sum(VIEW[c, "lot"] for c in ALL), "words", sum(VIEW[c, "words"] for c in ALL))
    for name, I in (("all", ALL), ("in", IN), ("out", OUT)): print(name, len(I), "kinds", len(set(K[I])), {a: (int(S(o, a, I).sum()), round(S(o, a, I).mean(), 3)) for a in ARMS[:5]}, "wrong", {a: sum(o[c, a][0] == "wrong" for c in I) for a in ARMS[:5]})
    for name, I in (("all", ALL), ("in", IN), ("out", OUT)):
        for a, b in (("inner", "again"), ("inner", "lot"), ("inner", "words"), ("inner", "own"), ("lot", "again"), ("own", "again")): print(f"  {name}: {a} less {b}", fmt(ci(S(o, a, I) - S(o, b, I), K[I])))
    sub = [c for c in ALL if (c, "near") in o]; print("sub", len(sub), {a: round(S(o, a, sub).mean(), 3) for a in ARMS})
    old = {(x["case"], x["arm"]): x["out"] for x in J("outcomes")}; print("cells equal to outcomes.json", sum((o[k][0] if o[k][0] != "none" else "nothing fits") == old[k] for k in old), "of", len(old))
