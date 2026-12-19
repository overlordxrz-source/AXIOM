"""Which kinds resemble each other? No network. FIRST VERSION (linear map between readings) saturated near 1 and was useless: results/X11/similar_linear_saturated.txt.
sim[i, j]: the X10 copy-check measure. A decoder (reading -> x) fitted on an instance of kind i is applied to a new instance of kind j, then refitted by an affine map on 1,500 told examples. R2, mean over 4 target instances, best of 4 stored ones."""
import sys, json, numpy as np; sys.path.insert(0, 'experiments/x11'); from kinds import E, KINDS
K = list(KINDS); r = np.random.default_rng(1105); S = np.zeros((16, 16)); st = []
def r2(F, x, G, y): F, G = np.c_[F, np.ones(len(F))], np.c_[G, np.ones(len(G))]; w = np.linalg.lstsq(F, x, rcond=None)[0]; return float(np.mean(1 - ((G @ w - y) ** 2).sum(0) / ((y - y.mean(0)) ** 2).sum(0)))
for k in K:
    for _ in range(4): I = E.Inst(KINDS[k](r), r); x = E.X(r, 4000); D = E.rff(I(x), 1.); st.append(np.linalg.solve(D.T @ D + 1e-2 * np.eye(E.NF), D.T @ (x - .5)))
for j, k in enumerate(K):
    Z = []
    for _ in range(4): I = E.Inst(KINDS[k](r), r); x, y = E.X(r, 1500), E.X(r, 1500); p, q = E.rff(I(x), 1.), E.rff(I(y), 1.); Z.append([r2(p @ w, x, q @ w, y) for w in st])
    S[:, j] = np.clip(np.array(Z), 0, 1).mean(0).reshape(16, 4).max(1)
json.dump(dict(kinds=K, sim=S.round(3).tolist()), open('results/X11/similar.json', 'w'))
for j, b in enumerate(K): o = [i for i in np.argsort(-S[:, j]) if i != j][:3]; print(f'{b:18s} itself {S[j, j]:.2f} | nearest', ', '.join(f'{K[i]} {S[i, j]:.2f}' for i in o))
