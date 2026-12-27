"""Looked at after SLIP1's reading, deciding nothing: how close was the call at a slip, and does the hesitation show where a slip is?   python3 look.py NPZ CHAINS"""
import sys, json, numpy as np, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import slip1
D = np.load(sys.argv[1]); Z, y, w, s, g, seen = (D[k] for k in ("Z", "y", "w", "slip", "g", "seen")); n = np.arange(len(y))
P = np.exp(Z - Z.max(1, keepdims=True)); P /= P.sum(1, keepdims=True)
print("chance among the ten digits at a slip: written digit, median %.2f; right digit, median %.2f; both together %.2f" % (np.median(P[n, w][s]), np.median(P[n, y][s]), np.median((P[n, w] + P[n, y])[s])))
q = np.sort(P, 1); m = q[:, -1] - q[:, -2]; print("lead of the first digit over the second: at slips, median %.2f; at right digits, median %.3f" % (np.median(m[s]), np.median(m[~s])))
d = (w - y) % 10; print("written minus right digit, modulo ten:", {int(k): int((d[s] == k).sum()) for k in np.unique(d[s])}, "| neighbours: %.2f" % np.isin(d[s], (1, 9)).mean())
a, b = -m[s], -m[~s]; print("a slip hesitates more than a right digit in %.3f of all pairs (half is chance)" % ((a[:, None] > b[None]).mean() + .5 * (a[:, None] == b[None]).mean()))
tot = {}                                   # right digits were drawn, six a chain: weigh them up to all right digits up to the slip
for l in open(sys.argv[2]):
    t = json.loads(l); st, k, p, tr = slip1.slip(t["a"], t["ops"], t["text"]); L = t["text"].split("\n"); tot[t["seed"]] = sum(len(slip1.LINE.match(L[j])[4]) for j in range(k)) + (p if st == "slip" else 0)
c = {k: ((g == k) & ~s).sum() for k in np.unique(g)}; W = np.array([tot[k] / c[k] if c[k] else 0 for k in g]); W[s] = 1; print("right digits in all", round(W[~s].sum()), "slips", s.sum())
for lim in (.2, .5, .8, .9): f = m < lim; print(f"lead under {lim}: holds {f[s].mean():.2f} of the slips and {W[f & ~s].sum() / W[~s].sum():.4f} of the right digits; one flagged digit in {W[f].sum() / max(1, (f & s).sum()):.1f} is a slip; taking the second digit there would mend {((np.argsort(-P, 1)[:, 1] == y) & f & s).sum()} slips and break {W[f & ~s].sum():.0f} right digits")
for k in range(0, 9): e = s & (seen[:, 5] == k); print("place", k, "slips", e.sum(), "of about", round(W[(seen[:, 5] == k)].sum()), end=" | ")
print()
