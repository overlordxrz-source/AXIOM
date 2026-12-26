"""repeats of any kind: score_extra.py KEY.json TRIES.json OUTPUT_OF_WORKFLOW [SAVE.json]"""
import collections, json, sys
K = json.load(open(sys.argv[1])); T = {t["id"]: t for t in json.load(open(sys.argv[2]))}; o = json.load(open(sys.argv[3])); o = o["result"] if isinstance(o, dict) and "result" in o else o; o = json.loads(o) if isinstance(o, str) else o
if len(sys.argv) > 4: json.dump(dict(tries=list(T.values()), answers=o), open(sys.argv[4], "w"), ensure_ascii=False)
c = collections.defaultdict(collections.Counter)
for x in o:
    t, a = T[x["id"]], x["r"]; m = K["machines"][t["m"]]; v = "died" if a is None else "UNKNOWN" if a["verdict"] == "UNKNOWN" else "right" if a["numbers"] == m["far"] else "WRONG"
    c[t["arm"]][v] += 1; print(t["arm"], t["m"], m["look"] + "+" + m["move"], m["state"], v, f"tests {len(t['asked'])}", "|", a and a["note_used"][:110], "|", a and a["rule"][:160].replace("\n", " "))
print({k: dict(v) for k, v in c.items()})
