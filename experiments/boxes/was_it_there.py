"""Was the answer in the tests a try had made? Every asked pair is given to all 20 combinations of looking and moving (written by us).
'there': one survivor (or several that agree) with repeated-slot agreement >= 2 fixes all three answers rightly. 'form only': the true combination survives with agreement >= 2, but an entry on the way is missing.
'not told apart': fewer than 2 agreements or survivors disagree. usage: was_it_there.py KEY.json TRIES.json ANSWERS.json|SAVED.json [arm]"""
import collections, json, sys
import layer
from worlds import *
def look_at(m, asked):
    lt = layer.tables(LOOK); C = [layer.Cand((l, k), lt[l], layer.MOVERS[k]) for l in LOOK for k in layer.MOVERS]
    for x, y in asked:
        for c in C: c.see(x, y)
    live = [c for c in C if not c.dead and c.agree >= 2]; true = [c for c in C if c.name == (m["look"], m["move"])][0]; ans = set()
    for c in live:
        tab = [c.foretell(x) for x in range(N)]
        try: ans.add(tuple(far(tab, s) for s in m["starts"]))
        except TypeError: ans.add(None)
    full = ans - {None}
    if len(full) == 1 and list(next(iter(full))) == m["far"]: w = "there"
    elif true in live: w = "form only" if len(live) == 1 or all(c.name[0] == true.name[0] for c in live) else "not told apart"
    else: w = "not told apart"
    return w, len(live), true.agree, len(true.mem), sum(not c.dead for c in C)
if __name__ == "__main__":
    K = json.load(open(sys.argv[1])); T = json.load(open(sys.argv[2])); T = T["tries"] if isinstance(T, dict) else T; A = json.load(open(sys.argv[3])); A = A["answers"] if isinstance(A, dict) else A
    A = {x["id"]: x["r"] for x in A}; c = collections.defaultdict(collections.Counter)
    for t in T:
        if t.get("trial") or t["id"] not in A or len(sys.argv) > 4 and t["arm"] != sys.argv[4]: continue
        m = K["machines"][t["m"]]
        if m["state"] != "whole": continue
        w, live, ag, mem, alive = look_at(m, t["asked"]); v = "right" if A[t["id"]]["numbers"] == m["far"] else A[t["id"]]["verdict"]
        c[t["arm"]][v + " / " + w] += 1; print(t["arm"], t["m"], m["look"] + "+" + m["move"], v, "|", w, f"| tests {len(t['asked'])}, true form: {ag} agreements, {mem} entries; {alive} of 20 not contradicted, {live} of them foretelling")
    for a, d in c.items(): print(a, dict(d))
