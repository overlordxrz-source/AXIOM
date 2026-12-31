"""GROUPS1: can it be foreseen from the statements which later problems need the same facts?   groups.py seen|fresh [shuffle]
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
A = A[:1500]; d = np.arange(1, WINDOW + 1); near = 1 / (1 + d / 5); out = {}
def put(k, v): out.setdefault(k, []).append(v)
for a in A:
    c = a + d; s = np.asarray((X[c] @ X[a].T).todense()).ravel(); Xc = X[c]; same = (mod[c] == mod[a]).astype(float); put("file order", overlap([a, *c[:T - 1]])); put("all-knowing", overlap(oracle(a, c)))
    for b in (.1, .2, .4, .8, 1.6): put(f"start + {b} x nearness", overlap([a, *c[np.argsort(-(s + b * near), kind="stable")[:T - 1]]]))
    for b in (0, .2, .5, 1, 2):  # grows the group: likeness to the whole group so far
        g, tot, left = [], s.copy(), np.ones(WINDOW, bool)
        for k in range(T - 1):
            pos = np.array([-1] + g); dist = np.abs(np.arange(WINDOW)[:, None] - pos).min(1); j = int(np.where(left, tot / (k + 1) + b / (1 + dist / 5), -9).argmax()); left[j] = False; g.append(j); tot = tot + np.asarray((Xc @ Xc[j].T).todense()).ravel()
        put(f"group + {b} x nearness", overlap([a, *c[g]]))
M = mod[A]; ms = np.unique(M); base = np.array(out["file order"]); top = np.array(out["all-knowing"])
for k, v in out.items():
    v = np.array(v); e = [(v - base)[M == m].sum() for m in ms]; r = [(top - base)[M == m].sum() for m in ms]; I = rng.integers(0, len(ms), (3000, len(ms))); b = np.array(e)[I].sum(1) / np.array(r)[I].sum(1); print(f"{k:26} {v.mean():.3f}  share of the room {sum(e) / sum(r):+.3f} [{np.quantile(b, .025):+.3f}, {np.quantile(b, .975):+.3f}]")
