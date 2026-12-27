"""HOLE1 listing test, looked at after the verdict: how many rules are named after one, two, three lists; strict and lenient reading"""
import sys, os, json, itertools as I, numpy as np; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import hole1 as h
key = json.load(open(h.R + "judge_key.json")); J = {}
for x in json.load(open(h.R + "judges_raw.json")):
    for m in x["answer"]["matches"]: c = key[x["id"]][m["description"] - 1]; J.setdefault((c["kind"], c["versions"][ord(m["rule"].strip()[0].upper()) - 65], c["draws"][m["list"] - 1]), []).append(m["verdict"])
for name, ok in (("same, by both judges", lambda v: v.count("SAME") == 2), ("same, by either (the limit's reading)", lambda v: "SAME" in v), ("same or near, by either", lambda v: v != ["NONE", "NONE"])):
    for what, Q in (("not usual", [(k, v) for k in h.F for v in h.V[k] if v != h.HO[k]["usual_guess"]]), ("usual", [(k, h.HO[k]["usual_guess"]) for k in h.F])):
        A = np.array([[ok(J[k, v, d]) for d in range(3)] for k, v in Q]); u = [np.mean([A[:, list(c)].any(1).mean() for c in I.combinations(range(3), n)]) for n in (1, 2, 3)]; miss = [q for q, a in zip(Q, A) if (~a).sum() >= 2]
        print(f"{name:40s} {what:9s}: named after one, two, three lists {u[0]:.2f} {u[1]:.2f} {u[2]:.2f}; missing in 2 of 3: {len(miss)} in {len({k for k, _ in miss})} kinds; never named: {[' '.join(q) for q, a in zip(Q, A) if not a.any()]}")
