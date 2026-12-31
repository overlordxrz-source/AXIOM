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
rows = []
for a in A:
    c = np.arange(a + 1, a + 1 + WINDOW); s = np.asarray((X[c] @ X[a].T).todense()).ravel(); r = [mod[a], fam[a]]
    near = lambda k: [a, *k[np.argsort(-s[k - a - 1], kind="stable")[:T - 1]]]
    other = c[mod[c] != mod[a]]; r += [overlap([a, *c[:T - 1]]), overlap(near(c)), overlap(oracle(a, c)), overlap([a, *rng.choice(c, T - 1, replace=False)])]
    r += [overlap([a, *other[:T - 1]]), overlap(near(other)), overlap(oracle(a, other))] if len(other) >= 50 else [np.nan] * 3
    rows.append(r)
R = np.array(rows, float); M = R[:, 0]; ms = np.unique(M); V = R[:, 2:]
fm = np.array([[np.nanmean(V[M == m][:, j]) if np.isfinite(V[M == m][:, j]).any() else np.nan for j in range(7)] for m in ms]); w = np.array([(M == m).sum() for m in ms]); mean = lambda i: np.nansum(fm[i] * w[i][:, None], 0) / (np.isfinite(fm[i]) * w[i][:, None]).sum(0)
B = np.array([mean(rng.integers(0, len(ms), len(ms))) for _ in range(4000)]); q = lambda v: f"[{np.quantile(v, .025):.3f}, {np.quantile(v, .975):.3f}]"; v = mean(np.arange(len(ms)))
print(f"{' '.join(sys.argv[1:])}: {N} problems, {len(A)} groups of {T}, {len(ms)} files")
for name, i in (("anywhere in the next 1000", 0), ("only from other files", 4)):
    f, s, o = v[i:i + 3]; b = B[:, i:i + 3]; print(f"{name}: file order {f:.3f} {q(b[:, 0])}  statements {s:.3f} {q(b[:, 1])}  all-knowing {o:.3f}   statements minus file order {s - f:+.3f} {q(b[:, 1] - b[:, 0])}  share of the room {(s - f) / (o - f):.2f} {q((b[:, 1] - b[:, 0]) / (b[:, 2] - b[:, 0]))}")
print("by lot", v[3].round(3)); [print("family", int(k), (R[:, 1] == k).sum(), np.nanmean(V[R[:, 1] == k], 0).round(3)) for k in np.unique(R[:, 1])]
