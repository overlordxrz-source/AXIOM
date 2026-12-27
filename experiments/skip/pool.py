"""Three unfinished problems, two of them MAY share both offsets, nobody says which.  Fewest readings in the world where problems 1 and 2 are partners, for plans that are right (with probability 1) whichever pair is the true one, or none.  r = 2, all sets of the sizes given.
python3 pool.py SIZE"""
import itertools as I, numpy as np, sys, time
r = 2; m = 3; k = 2*(r - 1) + 1
def world(pair):
    w = m*(k + 2); u = np.eye(w); A = [u[m*k + 2*t] for t in range(m)]; B = [u[m*k + 2*t + 1] for t in range(m)]
    if pair: A[pair[1]], B[pair[1]] = A[pair[0]], B[pair[0]]
    Q = []; X = []
    for t in range(m):
        b = t*k; x = u[b]; y = [u[b + 1 + j] for j in range(r - 1)]; z = [u[b + r + j] for j in range(r - 1)]; y.append(x + B[t] - sum(y, np.zeros(w))); z.append(x + A[t] - sum(z, np.zeros(w))); Q += y + [A[t] + sum((j + 1)*c for j, c in enumerate(y))] + z + [B[t] + sum((j + 1)*c for j, c in enumerate(z))]; X.append(x)
    return np.array(Q), np.array(X)
rank = lambda M: (np.linalg.svd(M, compute_uv=False) > 1e-7).sum(-1)
size = int(sys.argv[1]); a = time.time(); W = {p: world(p) for p in (None, (0, 1), (0, 2), (1, 2))}; n = 6*(r + 1); S = np.array(list(I.combinations(range(n), size))); good = only = 0; per = []
for P in np.array_split(S, max(1, len(S)//4000)):
    R = {}; T = {}
    for p, (Q, X) in W.items(): R[p] = rank(Q[P]); T[p] = rank(np.concatenate([Q[P], np.broadcast_to(X, (len(P),) + X.shape)], 1)) == R[p]
    told = T[0, 1]; ok = told & (T[None] | (R[None] > R[0, 1]))      # certain partner; and: a stranger shows itself
    good += ok.sum(); only += told.sum()
print(f"r = 2, three problems, {size} of {n} readings: plans that work when told that 1 and 2 are partners {only}, plans that work and would also notice strangers {good} | formulas: told {3*(2*r + 1) - 2*r}, not told who or whether {3*(2*r + 1) - r}, alone {3*(2*r + 1)} |", round(time.time() - a), "s")
