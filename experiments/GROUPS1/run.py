"""GROUPS1, the registered run: can it be foreseen from the statements which later problems need the same facts?   run.py seen|fresh [shuffle]
Record: results/X18/record.npz (42,131 theorems in file order; S = symbols of the statement, D = earlier facts the proof used). Names are never read.
A group = one problem and T - 1 of the next WINDOW problems. Overlap = 1 - (different needed facts) / (needed facts counted for each problem)."""
import sys, pathlib, numpy as np, scipy.sparse as sp
z = np.load(pathlib.Path(__file__).resolve().parents[2] / "results/X18/record.npz"); SET = sys.argv[1]; T, WINDOW, RARE = 10, 1000, 100; rng = np.random.default_rng(20270101)
n = len(z["fam"]); fam, mod = z["fam"], z["mod"]; csr = lambda v, p, w=None: sp.csr_matrix((np.ones(len(v), np.float32), v, p), shape=(n, int(max(v.max() + 1, w or 0))))
S, F = csr(z["S"], z["Sp"]), csr(z["D"], z["Dp"], n); S.sum_duplicates(); F.sum_duplicates(); S.data[:] = 1; F.data[:] = 1
use = np.asarray(F.sum(0)).ravel(); F = F[:, (use >= 1) & (use <= RARE)].tocsr()  # facts that nearly every proof uses make no group
need = np.asarray(F.sum(1)).ravel(); P = np.flatnonzero((need >= 1) & ~z["copy"]); F, S, fam, mod = F[P], S[P], fam[P], mod[P]; N = len(P)
df = np.asarray(S.sum(0)).ravel(); X = (S @ sp.diags(np.log(N / np.maximum(df, 1)))).tocsr(); X = (sp.diags(1 / np.sqrt(np.asarray(X.multiply(X).sum(1)).ravel() + 1e-9)) @ X).tocsr(); X.sort_indices()
if "shuffle" in sys.argv:  # control: needed facts exchanged among problems of one file
    o = np.arange(N)
    for m in np.unique(mod): i = np.flatnonzero(mod == m); o[i] = i[rng.permutation(len(i))]
    F = F[o]
def overlap(g): f = F[g]; return 1 - len(np.unique(f.indices)) / f.nnz
def oracle(a, c):  # sees the needed facts: adds the problem with the largest share already covered
    have = np.zeros(F.shape[1], np.float32); have[F[a].indices] = 1; g = [a]; Fc = F[c]; k = np.asarray(Fc.sum(1)).ravel(); left = np.ones(len(c), bool)
    for _ in range(T - 1): s = np.where(left, (Fc @ have) / k + 1e-3 * (Fc @ have), -1); j = int(s.argmax()); left[j] = False; g.append(c[j]); have[Fc[j].indices] = 1
    return g
files = np.unique(mod); seen = set(files[::4]); A = [a for a in range(N - WINDOW) if (mod[a] in seen) == (SET == "seen")]; A = np.array(A)[rng.permutation(len(A))[:3000]]
A = A[:3000]; d = np.arange(1, WINDOW + 1); names = ["file order", "all-knowing", "grown by statements", "start only", "by lot in the file"]; V = []
for a in A:
    c = a + d; Xc = X[c]; s = np.asarray((Xc @ X[a].T).todense()).ravel(); g, tot, left = [], s.copy(), np.ones(WINDOW, bool)
    for k in range(T - 1):  # likeness to the whole group so far, a little nearness (.2, chosen on the seen files)
        dist = np.abs(np.arange(WINDOW)[:, None] - np.array([-1] + g)).min(1); j = int(np.where(left, tot / (k + 1) + .2 / (1 + dist / 5), -9).argmax()); left[j] = False; g.append(j); tot = tot + np.asarray((Xc @ Xc[j].T).todense()).ravel()
    own = c[mod[c] == mod[a]]; own = own if len(own) >= T - 1 else c[:T - 1]
    V.append([overlap([a, *c[:T - 1]]), overlap(oracle(a, c)), overlap([a, *c[g]]), overlap([a, *c[np.argsort(-s, kind="stable")[:T - 1]]]), overlap([a, *rng.choice(own, T - 1, replace=False)])])
V = np.array(V); M = mod[A]; ms = np.unique(M); E = np.array([(V - V[:, :1])[M == m].sum(0) for m in ms]); W = np.array([V[M == m].sum(0) for m in ms]); w = np.array([(M == m).sum() for m in ms]); I = rng.integers(0, len(ms), (5000, len(ms)))
print(f"{' '.join(sys.argv[1:])}: {len(A)} groups of {T}, {len(ms)} files"); q = lambda b: f"[{np.quantile(b, .025):+.3f}, {np.quantile(b, .975):+.3f}]"
for j, k in enumerate(names): b = E[I, j].sum(1); print(f"{k:22} overlap {V[:, j].mean():.3f} {q(W[I, j].sum(1) / w[I].sum(1))}   minus file order {E[:, j].sum() / w.sum():+.4f} {q(b / w[I].sum(1))}   share of the room {E[:, j].sum() / E[:, 1].sum():+.3f} {q(b / E[I, 1].sum(1))}")
for f in np.unique(fam[A]): i = fam[A] == f; print("family", int(f), i.sum(), V[i].mean(0).round(3), "share", ((V[i, 2] - V[i, 0]).sum() / (V[i, 1] - V[i, 0]).sum()).round(3))
