"""Reviewer's diagnostic (not a registered test): at one step, how well does a straight-line probe read the right digit
(a) carried over from the three OTHER scored kinds, (b) fitted on the same kind (5 folds)? Raw accuracy, no output used.
Least squares to one-hot answers with ridge; best ridge reported for each (an optimistic ceiling for both).
usage: OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 python3 -I probe.py STEPINDEX"""
import glob, json, sys, time
import numpy as np

t0 = time.time(); J = int(sys.argv[1]); STEPS = [8, 22, 29, 33, 36, 39, 41, 43, 44]
R = "/Users/overlord/Projects/AXIOM"; KINDS = ["ratio", "rest", "digit", "count"]; LAM = [1e-1, 1., 1e1, 1e2, 1e3]
dig = lambda x: x.strip("\u2581 ") in list("0123456789")
ans = {}
for l in open(f"{R}/results/LOST2/run.jsonl"):
    d = json.loads(l)
    if d["kind"] in KINDS and dig(d["top"][0][0]): ans[d["kind"], d["seed"]] = (d["y"], int(np.argmax(d["z2"])))
X, Y, W = {}, {}, {}
for k in KINDS:
    xs, ys, ws = [], [], []
    for f in sorted(glob.glob(f"{R}/scratch/lost2/run/{k}_*.npz")):
        with np.load(f) as z:
            x = z["X"][:, J].astype(np.float32)
            for i, s in enumerate(z["seed"].tolist()):
                if (k, s) in ans: xs.append(x[i]); ys.append(ans[k, s][0]); ws.append(ans[k, s][1])
    x = np.stack(xs); X[k] = x - x.mean(0); Y[k] = np.array(ys); W[k] = np.array(ws)
sd = np.sqrt(np.mean([X[k].var(0) for k in KINDS], 0)) + 1e-3
for k in KINDS: X[k] = X[k] / sd
oh = np.eye(10, dtype=np.float32)
G = {k: X[k].T @ X[k] for k in KINDS}; B = {k: X[k].T @ oh[Y[k]] for k in KINDS}; BW = {k: X[k].T @ oh[W[k]] for k in KINDS}
print(f"step {STEPS[J]} loaded, {time.time() - t0:.0f} s", flush=True)
for k in KINDS:
    O = [o for o in KINDS if o != k]; n = sum(len(Y[o]) for o in O)
    e, V = np.linalg.eigh(sum(G[o] for o in O) / n); b = V.T @ (sum(B[o] for o in O) / n); bw = V.T @ (sum(BW[o] for o in O) / n); P = X[k] @ V
    acc = {l: float(((P @ (b / (e + l / 1e3)[:, None])).argmax(1) == Y[k]).mean()) for l in LAM}
    accw = {l: float(((P @ (bw / (e + l / 1e3)[:, None])).argmax(1) == W[k]).mean()) for l in LAM}
    # same kind, 5 folds, dual form
    F = np.random.RandomState(0).permutation(len(Y[k])) % 5; same = {l: 0. for l in LAM}
    for f in range(5):
        tr, te = F != f, F == f; Xt = X[k][tr]; K = Xt @ Xt.T / tr.sum(); ek, U = np.linalg.eigh(K); c = U.T @ oh[Y[k][tr]]; Kte = X[k][te] @ Xt.T / tr.sum()
        for l in LAM: same[l] += float(((Kte @ U @ (c / (ek + l / 1e3)[:, None])).argmax(1) == Y[k][te]).sum())
    same = {l: v / len(Y[k]) for l, v in same.items()}
    common = np.bincount(Y[k]).max() / len(Y[k])
    print(f"{k} step {STEPS[J]}: commonest {common:.3f} | carried probe, right digit: best {max(acc.values()):.3f} {acc} | carried probe, written digit: best {max(accw.values()):.3f} | same-kind probe: best {max(same.values()):.3f} {same} | {time.time() - t0:.0f} s", flush=True)
