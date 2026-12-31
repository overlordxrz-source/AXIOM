"""Review: C1 with 'tells' alone and with the list as floor; sum on the 20 problems of sum30; share of draws rejected."""
import json, os, sys; H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(H, ".."))
import numpy as np
from world import Asked
from fields_new import NEW
D = json.load(open(os.path.join(H, "../../../results/NEXTQ/test.json"))); a = {"all": [], "20": []}
for k, (f, g) in enumerate(NEW.items()):
    Z = np.array(D["res"][f], float); X = 100 * (Z[:, 1:] / Z[:, :1] - 1); m = np.nanmean(X, 0); a["20"].append([X[:20, 3].mean(), X[:20, 4].mean()]); r = np.random.default_rng(6000 + k); c = [0, 0, 0]
    while c[0] < 100:
        W, F = g(r); W = np.asarray(W, float); F = np.asarray(F).astype(int); u = F[W > 0]
        if len(u) < 4 or np.bincount(u).max() / len(u) >= .97: c[1] += 1; continue
        if Asked(W, F).V[-1] >= 1.2: c[0] += 1
        else: c[2] += 1
    print(f"{f:11} C1 share: sum {1 - m[3] / m[0]:.2f}, tells alone {1 - m[2] / m[0]:.2f}, decides alone {1 - m[1] / m[0]:.2f}; sum with the list as floor {1 - m[3] / m[5]:.2f} | kept 100, rejected nearly constant {c[1]}, too cheap {c[2]}")
print("first 20 problems: sum, sum30", np.mean(a["20"], 0).round(2))
