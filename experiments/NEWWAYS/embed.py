"""python embed.py dev|fresh : at most 120 papers per way and field, first sentence only, the library's small text model (384 numbers)."""
import sys, pickle, pathlib, numpy as np
H = pathlib.Path(__file__).resolve(); R = H.parents[2] / "scratch"; sys.path[:0] = [str(H.parent), str(H.parents[3] / "AXIOM-Library")]
from build import Model
SET = sys.argv[1]; CAP = 120; D = pickle.load(open(R / f"newways_{SET}.pkl", "rb")); D = [D[i] for i in np.random.default_rng(20270102).permutation(len(D))]; n = {}; K = []
for r in D:  # a paper stays if at least one of its ways still has room in its field
    k = [(w, r[1]) for w in r[3] if n.get((w, r[1]), 0) < CAP]
    if k:
        K.append(r)
        for x in k: n[x] = n.get(x, 0) + 1
m = Model(); o = sorted(range(len(K)), key=lambda i: len(K[i][4])); V = np.empty((len(K), 384), np.float32); print(len(D), "->", len(K), flush=True)
for i in range(0, len(o), 32):
    V[o[i:i + 32]] = m([K[j][4] for j in o[i:i + 32]])
    if i % 9600 == 0: print(i, flush=True)
np.save(R / f"newways_{SET}.npy", V); pickle.dump(K, open(R / f"newways_{SET}_kept.pkl", "wb")); print("done")
