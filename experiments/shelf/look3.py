"""SHELF2, looked at afterwards: how many questions must share one reading of the shelf before 'everything' pays; and misses beside ALONE on the same questions.  python3 look3.py"""
import os, sys, numpy as np; H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H); import shelf2 as Z, shelf1 as A
X, P, raw, T, e = Z.rows("loop"); shelf = 1.77*np.mean([len(p["prompt"].split()) for p in P if p["arm"] == "everything"]); W = {a: np.mean([x["tokens"] for x in raw if x["id"].rsplit("_", 2)[0] == a])/12 for a in ("alone", "five", "everything")}; R5 = 1253
print(f"tokens of the shelf a call {shelf:.0f}; written a question {W}")
for name, f in (("a read token like a written one", 1), ("a read token at a fifth", .2)):
    al, fi = 213*f + W["alone"], R5*f + W["five"]; ev = lambda n: shelf*f/n + W["everything"]; print(f"{name}: alone {al:.0f}, five {fi:.0f}, everything with 1, 3, 6, 12, 24 questions a reading", [round(ev(n)) for n in (1, 3, 6, 12, 24)], "| cheaper than alone from", next(n for n in range(1, 99) if ev(n) < al), "| cheaper than five from", next(n for n in range(1, 99) if ev(n) < fi))
al = {}; [al.setdefault((t["kind"], t["build"]), []).append(t["right"]) for t in T if t["arm"] == "alone"]
for a in ("five", "words", "without"): t = [t for t in T if t["arm"] == a and not t["has"]]; print(f"{a}: no true card shown in {len(t)} tries, right {np.mean([x['right'] for x in t]):.2f}; alone on the same questions {np.mean([np.mean(al[x['kind'], x['build']]) for x in t]):.2f}")
for a in ("five", "words", "without"):
    n = [t for t in T if t["arm"] == a and t["named"] is not None and not t["named_true"]]; print(a, "named a false one", len(n), "| wrong", [(t["draw"], t["kind"], t["build"], "alone right in", sum(al[t["kind"], t["build"]]), "of 2") for t in n if not t["right"]])
