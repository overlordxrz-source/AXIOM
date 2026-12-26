"""usage: score.py KEY.json RESULTS.json (list of {id, r}); written before any counted result was read"""
import collections, json, re, sys
from worlds import *
from notes import NOTES
K, R = json.load(open(sys.argv[1])), {x["id"]: x["r"] for x in json.load(open(sys.argv[2]))}
T = collections.defaultdict(collections.Counter); rows = []
for t in K["tries"]:
    if t["trial"] or t["id"] not in R: continue
    m, a = K["machines"][t["m"]], R[t["id"]]
    if a is None: T[t["arm"]]["no answer (agent died)"] += 1; continue
    v = "UNKNOWN" if a["verdict"] == "UNKNOWN" else "right" if a["numbers"] == m["far"] else "WRONG"
    kind = [BUILDS[NOTES[k][0]] for k in t["shelf"]] if t["shelf"] and t["shelf"] != ["told"] else []
    true = {i + 1 for i, (l, mv) in enumerate(kind) if l == m["look"] or mv == m["move"]} if t["arm"] in ("with", "two_with", "broken") else set()
    if t["arm"] in ("with", "broken"): true = {i + 1 for i, p in enumerate(kind) if list(p) == [m["look"], m["move"]]}
    named = {int(x) for x in re.findall(r"\d+", a["note_used"])}
    link = bool(true) and (true <= named if t["arm"] == "two_with" else bool(true & named))
    c = T[t["arm"]]; c["n"] += 1; c[v] += 1
    if true: c["link found"] += link; c["link found, not answered right"] += link and v != "right"
    if t["arm"] == "two_with": c["one half named"] += bool(true & named) and not link
    rows.append((t["arm"], t["m"], m["look"] + "+" + m["move"], v, f"tests {len(t['asked'])}", f"named {a['note_used'][:30]!r} true {sorted(true)}", a["rule"][:230], a["contradiction"][:230], a["project_text"][:80]))
for k in ("bare", "without", "with", "told", "two_without", "two_with", "broken", "lawless"): print(f"{k:12s}", dict(T[k]))
print()
for x in sorted(rows): print(*x, sep=" | ")
