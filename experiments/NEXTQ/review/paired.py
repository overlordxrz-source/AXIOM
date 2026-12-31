"""Review: paired differences from control.npz (mean of three seeds), problems redrawn inside each field; seeds redrawn too."""
import os, numpy as np
Z = np.load(os.path.join(os.path.dirname(os.path.abspath(__file__)), "control.npz")); N = ["far", "none", "none2", "mixed", "monotone", "far3", "far4"]; r = np.random.default_rng(3)
net = lambda f: Z[f][:, 5:26].reshape(-1, 7, 3); four = ["board", "percolation", "machine", "jobs"]; six = ["signposts", "diagnosis", "game", "automaton", "row", "puzzle"]
def diff(fs, a, b, pick=lambda f: slice(None)):
    B = []
    for _ in range(4000):
        s, t = r.integers(0, 3, 3), r.integers(0, 3, 3); m = []
        for f in fs: X = net(f)[pick(f)]; i = r.integers(0, len(X), len(X)); m.append(X[i][:, N.index(a)][:, s].mean() - X[i][:, N.index(b)][:, t].mean())
        B.append(np.mean(m))
    m = np.mean([net(f)[pick(f)][:, N.index(a)].mean() - net(f)[pick(f)][:, N.index(b)].mean() for f in fs]); return f"{m:+.3f} [{np.percentile(B, 2.5):+.3f}, {np.percentile(B, 97.5):+.3f}]"
for a, b in (("monotone", "mixed"), ("monotone", "none2"), ("monotone", "none"), ("monotone", "far"), ("far3", "far4"), ("mixed", "none")):
    print(f"{a} minus {b}: four {diff(four, a, b)} | six {diff(six, a, b)} | fresh T-monotone {diff(['T-monotone'], a, b)} | fresh T-mixed {diff(['T-mixed'], a, b)}")
    print("    by field", {f: round(float(net(f)[:, N.index(a)].mean() - net(f)[:, N.index(b)].mean()), 2) for f in four + six})
big = [f for f in ("signposts", "automaton", "T-monotone", "T-mixed")]
print("one way only, best price at least 2.5:")
for f in big + four:
    p = (Z[f][:, 27] == 1) & (Z[f][:, 26] >= 2.5); print(f"  {f:11} {p.sum():3d} problems", dict(zip(N, np.round(net(f)[p].mean((0, 2)), 2).tolist())) if p.sum() else "")
