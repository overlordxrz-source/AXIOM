"""Two problems of the shared-recovery family, partner UNSURE.  Worlds: both offsets shared, only a, only b, none.  A set of readings is judged in the world where the partner is true:
 it must give both answers there, and a world in which an answer would come out wrong must show itself (some reading foretold by the true-partner world and free in the other).
Smallest number of readings, over ALL sets.   python3 partner.py R"""
import itertools as I, numpy as np, sys, time
def world(r, a_shared, b_shared):
    k = 2*(r - 1) + 1; w = 2*k + 4; u = np.eye(w); A = [u[2*k], u[2*k if a_shared else 2*k + 1]]; B = [u[2*k + 2], u[2*k + 2 if b_shared else 2*k + 3]]; Q = []; X = []
    for t in (0, 1): b = t*k; x = u[b]; y = [u[b + 1 + j] for j in range(r - 1)]; z = [u[b + r + j] for j in range(r - 1)]; y.append(x + B[t] - sum(y, np.zeros(w))); z.append(x + A[t] - sum(z, np.zeros(w))); Q += y + [A[t] + sum((j + 1)*c for j, c in enumerate(y))] + z + [B[t] + sum((j + 1)*c for j, c in enumerate(z))]; X.append(x)
    return np.array(Q), X
def rank(M): return (np.linalg.svd(M, compute_uv=False) > 1e-7).sum(-1)
def table(r, sizes):
    names = {"both": (1, 1), "only a": (1, 0), "only b": (0, 1), "none": (0, 0)}; W = {k: world(r, *v) for k, v in names.items()}; n = 4*r + 4; out = {}
    lab = ["y1"]*r + ["A1"] + ["z1"]*r + ["B1"] + ["y2"]*r + ["A2"] + ["z2"]*r + ["B2"]
    for m in sizes:
        S = np.array(list(I.combinations(range(n), m))); R = {}; T = {}
        for k, (Q, X) in W.items():
            for part in (np.array_split(np.arange(len(S)), max(1, len(S)//20000)),): R[k] = np.concatenate([rank(Q[S[p]]) for p in part]); T[k] = np.concatenate([(rank(np.concatenate([Q[S[p]], np.broadcast_to(np.array(X), (len(p),) + np.array(X).shape)], 1)) == R0) for p, R0 in zip(part, np.split(R[k], np.cumsum([len(p) for p in part])[:-1]))])
        safe = {k: T[k] | (R[k] > R["both"]) for k in W}      # in world k either the answers follow without the partner, or the difference shows itself
        c = {"partner certain": T["both"], "partner or none": T["both"] & safe["none"], "partner, half partner or none": T["both"] & safe["none"] & safe["only a"] & safe["only b"], "no partner known": T["none"]}
        Q, X = W["none"]; first = np.concatenate([rank(np.concatenate([Q[S[p]], np.broadcast_to(X[0], (len(p), 1, len(X[0])))], 1)) == R["none"][p] for p in part]) | np.concatenate([rank(np.concatenate([Q[S[p]], np.broadcast_to(X[1], (len(p), 1, len(X[1])))], 1)) == R["none"][p] for p in part]); c.update({k + ", one finished by itself": v & first for k, v in list(c.items())[:3]})
        for k, v in c.items():
            if v.any() and k not in out: i = S[np.where(v)[0][0]]; out[k] = m; print(f"r = {r}: {k:58s} {m:3d} readings, {v.sum()} plans, one of them:", " ".join(f"{q}x{sum(lab[j] == q for j in i)}" for q in dict.fromkeys(lab[j] for j in i)), flush=True)
    return out
if __name__ == "__main__":
    r = int(sys.argv[1]); a = time.time(); print(table(r, range(2*r + 1, 4*r + 3) if r < 4 else (2*r + 2, 3*r + 1, 3*r + 2)), "formulas: certain", 2*r + 2, "| finish one first, partner certain", 3*r + 1, "| alone", 4*r + 2, "|", round(time.time() - a), "s")
