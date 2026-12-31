"""UNLOCK1: at which place does the search of `recall.py before` put the earlier result that removed the obstacle? Only works before the stuck one, notes of today."""
import json, os, sys
sys.path.insert(0, "scripts")
import recall as R
key = json.load(open(sys.argv[1], encoding="utf-8"))
born = json.load(open(sys.argv[2]))["born"]
rows = R.experiments(); by = {d["id"]: d for d in rows}
def read(f):
    try: return open(f, encoding="utf-8", errors="ignore").read()
    except OSError: return ""
for c in key:
    w = R.connect.Work([d for d in rows if born.get(d["id"], 9e18) < born[c["B"]]], read, R.STOP)
    a, o = w.nearest(c["obstacle"]), w.by_index(c["obstacle"])
    place = lambda l: l.index(c["A"]) + 1 if c["A"] in l else 999
    print(c["case"], c["B"], c["A"], "before", place(a), "old", place(o), "steps back", c["last"] - c["A_new"], flush=True)
