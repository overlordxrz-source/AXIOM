"""Reviewer's check: duplicates, pilot overlap, one state file per seed, fold sizes, cross-kind sharing of numbers."""
import collections, glob, json, sys
import numpy as np
sys.path.insert(0, "/Users/overlord/Projects/AXIOM/experiments/lost")
import tasks

R = "/Users/overlord/Projects/AXIOM"
D = [json.loads(l) for l in open(f"{R}/results/LOST2/run.jsonl")]
print("answers", len(D), collections.Counter(d["kind"] for d in D))
ks = collections.Counter((d["kind"], d["seed"]) for d in D)
print("(kind, seed) counted twice:", sum(v > 1 for v in ks.values()))
print("fields:", sorted(D[0].keys()))
pil = [json.loads(l) for l in open(f"{R}/results/LOST2/pilot.jsonl")]
print("pilot", len(pil), collections.Counter(d["kind"] for d in pil))
for k in ["ratio", "rest", "digit", "count"]:
    seeds = sorted(d["seed"] for d in D if d["kind"] == k)
    texts = [tasks.make(k, s)["q"] for s in seeds]
    ys = {s: d["y"] for d in D if d["kind"] == k for s in [d["seed"]]}
    ok_y = all(tasks.make(k, s)["y"] == ys[s] for s in seeds)
    ptexts = set(x["q"] for x in tasks.several(k, 900000, 200))
    print(k, "n", len(seeds), "seed range", seeds[0], seeds[-1], "distinct texts", len(set(texts)), "in pilot", sum(t in ptexts for t in texts), "y agrees with generator", ok_y,
          "g == text", all(d["g"] + "" == d["g"] for d in D if d["kind"] == k))
# one state per seed
for k in ["ratio", "rest", "digit", "count", "diff", "letters", "sums", "near", "place5"]:
    S = []
    for f in sorted(glob.glob(f"{R}/scratch/lost2/run/{k}_*.npz")):
        with np.load(f) as z: S += z["seed"].tolist()
    c = collections.Counter(S); n = sum(1 for d in D if d["kind"] == k)
    print(k, "state rows", len(S), "distinct seeds", len(c), "seeds with two states", sum(v > 1 for v in c.values()), "answers", n)
# folds of the scored kinds and the share of answers
z = np.load(f"{R}/scratch/lost2/read/real_ratio.npz"); print("ratio fold sizes", np.bincount(z["ratio/F"]))
# same numbers in ratio: how often does the same divisor b recur, and with the same answer, across folds
q = [tasks.make("ratio", d["seed"])["q"] for d in D if d["kind"] == "ratio"]
b = collections.Counter(t.split("divided by ")[1].split("?")[0] for t in q); print("ratio: distinct divisors", len(b), "max repeats", max(b.values()))
