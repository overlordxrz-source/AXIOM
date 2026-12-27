"""what the reader of answers as registered (e30af793) would have found, by arm; and what that does to the table"""
import sys; sys.path.insert(0, "/Users/overlord/Projects/AXIOM/results/HOLE1_review/code"); from own_table import *
def old(t, n):
    g = {int(m[1]): m[2] for m in re.finditer(r"(?ms)^\W*D(?:ESCRIPTION)?\s*(\d+)\W*?$(.*?)(?=^\W*D(?:ESCRIPTION)?\s*\d+\W*?$|\Z)", t or "")}
    return [[m[1].strip() for m in re.finditer(r"(?m)^\s*\**\d+[.)]\**\s*(.+)$", g.get(i, ""))][:6] for i in range(1, n+1)]
lost = {}; empty = {}; o = {}; changed = []
for pid, p in P.items():
    r = old(RAW[pid]["answer"], len(p["cases"]))
    for i, c in enumerate(p["cases"]):
        now = [D[k] for k in (f"{pid}|{i}|{q}" for q in range(1, 7)) if k in D]; a = p["arm"]; lost[a] = lost.get(a, 0) + len(now) - len(r[i]); empty[a] = empty.get(a, 0) + (len(r[i]) == 0)
        o[c, a] = settle([D[f"{pid}|{i}|{q}"] for q in range(1, len(r[i])+1) if f"{pid}|{i}|{q}" in D], C[c]["kind"], C[c]["version"]) + (pid, i)
        if len(r[i]) != len(now): changed.append((pid, i, len(r[i]), len(now), VIEW[c, a]))
print("rules lost by the registered reader, by arm", lost, "| cases with no rule at all", empty); print("answers read differently", changed)
print("rules a case now, by arm", {a: round(np.mean([sum(f"{pid}|{i}|{q}" in D for q in range(1, 7)) for pid, p in P.items() if p["arm"] == a for i in range(len(p["cases"]))]), 2) for a in ARMS})
new = build()
for nm, z in (("registered reader", o), ("reader used", new)): print(nm, {a: int(S(z, a, IN).sum()) for a in ARMS[:5]}, "gain", fmt(ci(S(z, "inner", IN) - S(z, "again", IN), K[IN])), "over lot", fmt(ci(S(z, "inner", IN) - S(z, "lot", IN), K[IN])))
for pid in sorted({x[0] for x in changed}): print("\n==", pid, repr(RAW[pid]["answer"][:260]), "...", repr(RAW[pid]["answer"][-60:]))
# status by arm
print("\nstatus of the rules by arm, all cases"); import collections
for a in ARMS: q = collections.Counter(D[k]["status"] for k in D if k.startswith(a + "_") and "|" in k); n = sum(q.values()); print("  ", a, n, {s: round(v/n, 3) for s, v in q.items()}, "errors when run", sum(isinstance((D[k].get("gives") or [None])[0], dict) for k in D if k.startswith(a + "_") and "|" in k))
print("in the 41:"); 
for a in ARMS[:5]:
    q = collections.Counter(); 
    for pid, p in P.items():
        if p["arm"] == a:
            for i, c in enumerate(p["cases"]):
                if VIEW[c, "inner"]:
                    for r in range(1, 7):
                        k = f"{pid}|{i}|{r}"; q[D[k]["status"] if k in D else "no rule"] += 1
    print("  ", a, dict(q))
