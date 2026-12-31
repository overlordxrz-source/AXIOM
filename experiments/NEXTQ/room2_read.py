"""Reads results/NEXTQ/room2.log (rounded to .01): differences to 'nothing', fields redrawn 20,000 times. After the result, exploratory."""
import re, numpy as np
R = [l for l in open("results/NEXTQ/room2.log", encoding="utf-8") if "one way: " in l and "|" in l and l[0].isalpha()]
n = [l.split()[0] for l in R]; X = np.array([[float(v) for v in re.findall(r"-?\d+\.\d+", l)] for l in R]); one = X[:, 5] == 1
A = ["nothing", "wider and longer", "told: one way", "told: all three", "random number"]; r = np.random.default_rng(1)
for g, m in [("all fields", one | True), ("without diagnosis", np.array([k != "diagnosis" for k in n])), ("fields always one way", one), ("the other fields", ~one)]:
    Y = X[m]; print(f"{g} ({len(Y)})")
    for j, a in enumerate(A):
        d = Y[:, j] - Y[:, 0]; b = d[r.integers(len(d), size=(20000, len(d)))].mean(1); print(f"  {a:18} mean {Y[:, j].mean():.3f}   minus nothing {d.mean():+.3f}  95% {np.quantile(b, .025):+.3f} to {np.quantile(b, .975):+.3f}")
    d = Y[:, 2] - Y[:, 1]; b = d[r.integers(len(d), size=(20000, len(d)))].mean(1); print(f"  told one way minus wider and longer {d.mean():+.3f}  95% {np.quantile(b, .025):+.3f} to {np.quantile(b, .975):+.3f}")
