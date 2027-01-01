"""FREETHOUGHT: what does it cost to read the three hidden operations whole, against the bill of the best rule S? Practice worlds only (PROPOSE2).
After that every value of every term follows by thinking alone: checked by rebuilding all terms from the tables that were read."""
import sys, pathlib, numpy as np; R = pathlib.Path(__file__).resolve().parents[2]; sys.path[:0] = [str(R / "experiments/PROPOSE2"), str(R / "experiments/PROPOSE2/rules")]
from noleak import *; from simple3 import FOUND3; from world import L, OP, start, T, R as RIGHT; from multiprocessing import Pool
def one(s):
    w = Mended(s); S = bill_m(w, FOUND3[list(FOUND3)[2]]); m = round(w.N ** (1 / 3)); X = w.V[:3]; read = {}; cost = 0
    for o in range(3):
        t = next(k for k in range(start[1], start[2]) if OP[k] == o and L[k] == 0 and RIGHT[k] == 1); tab = np.full((m, m), -1, np.int8)
        for i in range(w.N):
            a, b = X[0, i], X[1, i]
            if tab[a, b] < 0: tab[a, b] = w.V[t, i]; cost += 1                       # one operation on one assignment
        read[o] = tab
    V = w.V[:3].copy(); V = np.vstack([V, np.zeros((T - 3, w.N), np.int8)])
    for n in (1, 2, 3):
        k = np.arange(start[n], start[n + 1])
        for o in range(3): q = k[OP[k] == o]; V[q] = read[o][V[L[q]], V[RIGHT[q]]]
    return S, cost, bool((V == w.V).all())
if __name__ == "__main__":
    with Pool(2) as P: B = np.array(P.map(one, range(int(sys.argv[1])), 2), float)
    print(f"{len(B)} practice worlds: S {B[:, 0].sum():.0f}, reading the three tables {B[:, 1].sum():.0f} = {B[:, 1].sum() / B[:, 0].sum():.4f} of S (largest single world {(B[:, 1] / B[:, 0]).max():.3f}); all terms rebuilt exactly in {int(B[:, 2].sum())}")
