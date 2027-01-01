"""Reviewer: reads kinds.jsonl"""
import json, pathlib, numpy as np
from collections import defaultdict
L = [json.loads(x) for x in open(pathlib.Path(__file__).parent / "kinds.jsonl")]; F = [d for d in L if d["rank"] == 5]; n = len(F); Z = sum(d["size"] for d in F); A = 1 << 32
def row(name, g): S = [d for d in F if g(d)]; print(f"{name:58s} kinds {len(S):3d} ({len(S)/n:.3f})  by lot, exact {sum(d['size'] for d in S)/Z:.4f}  by 4,000 draws {sum(d['share'] for d in S)/sum(d['share'] for d in F):.4f}")
print("kinds", len(L), "needing all five", n, "share of all 2^32 questions needing all five", Z / A)
row("champion", lambda d: d["champion"]); row("clash by 17 prices", lambda d: d["clash17"]); row("clash, exact, all strict prices", lambda d: d["clash"]); row("one view for all prices but the way in it changes", lambda d: not d["clash"] and not d["champion"])
row("clash among plain prices d^.25..d^4, 2^d", lambda d: d["natclash"]); row("clash among d, d^1.5, d^2, d^3, d^4, 2^d", lambda d: d["convexclash"])
print("smallest lead of a needed corner:", min(d["lead"] for d in F if not d["champion"])); print("largest weight in witnesses:", max(max(w) for d in F for w in d["witness"]))
print("missed by the 17:", [(d["f"], d["yes"], d["best"] - d["comb"], round(d["share"], 4)) for d in F if d["clash"] and not d["clash17"]])
print("kinds never drawn in 4,000:", sum(d["share"] == 0 for d in F), "| largest kinds:", [(d["yes"], round(d["size"] / Z, 3), round(d["share"], 3), d["champion"], d["clash"]) for d in sorted(F, key=lambda d: -d["size"])[:12]])
by = defaultdict(list); [by[d["yes"]].append(d) for d in F]; big = {k: v for k, v in by.items() if len(v) > 4}
print("by yes:", {k: (len(v), sum(d["champion"] for d in v), sum(d["clash"] for d in v), "lot champion %.2f" % (sum(d["size"] for d in v if d["champion"]) / sum(d["size"] for d in v))) for k, v in sorted(by.items())})
rng = np.random.default_rng(1); c = np.array([d["champion"] for d in F]); ix = [[i for i, d in enumerate(F) if d["yes"] == k] for k in big]; M = []
for _ in range(20000): p = rng.permutation(c); M.append(sum(0 < p[i].sum() < len(i) for i in ix))
print("V3 if champions were dealt out blindly: numbers mixed (of %d)" % len(ix), {int(a): int(b) for a, b in zip(*np.unique(M, return_counts=True))})
exp = sum(len(i) * (c[i].mean() * (1 - c[i].mean())) for i in ix); print("share of the spread in champion explained by number of yes worlds (groups of 5+): %.3f" % (1 - exp / sum(len(i) for i in ix) / (c[sum(ix, [])].mean() * (1 - c[sum(ix, [])].mean()))))
for nm, S in (("clash, exact", [d for d in F if d["clash"]]), ("no champion", [d for d in F if not d["champion"]]), ("all 188", F)):
    w = np.array([d["size"] for d in S], float); q = lambda v: f"middle {np.median(v):.3%} largest {np.max(v):.3%} by lot mean {np.average(v, weights=w):.3%}"
    print(nm, len(S)); u = np.array([d["loss_kind"] for d in S]); print("   any strict price, kind choice of average-best view: unbounded in", int(np.isinf(u).sum()), "| finite ones", q(u) if not np.isinf(u).any() else (np.median(u[~np.isinf(u)]), np.max(u[~np.isinf(u)])))
    for j, t in enumerate(("lucky", "unlucky")): print(f"   {t} average-best view: plain prices", q([d["natloss"][j] for d in S]), "| factor 2:", q([d["mild"]["2"][j] for d in S]), "| factor 10:", q([d["mild"]["10"][j] for d in S]))
    print("   17 prices, lucky", q([d["loss17"] for d in S]))
