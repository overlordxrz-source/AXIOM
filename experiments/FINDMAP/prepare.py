"""FINDMAP: writes for n things, for every question g (truth table as a number): its build (orbit under affine maps, f and not-f apart) and the set of its best views as bits.   python prepare.py N"""
import sys, pathlib, numpy as np
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "BESTVIEWS")); from views import bases, tables, price
n = int(sys.argv[1]); N = 1 << n; P = tables(bases(n), n); ALL = ((np.arange(1 << N)[:, None] >> np.arange(N)) & 1).astype(np.uint8); W = 1 << np.arange(N)
T = price(ALL, n); pr = np.stack([T[ALL[:, p] @ W] for p in P], 1); B = pr == pr.min(1)[:, None]; X = np.arange(N); kind = np.full(1 << N, -1); k = 0
gens = [X ^ (1 << i) for i in range(n)] + [X ^ (((X >> i) & 1) << j) for i in range(n) for j in range(n) if i != j]
for f in range(1 << N):
    if kind[f] < 0:
        todo = np.array([f]); kind[f] = k
        while len(todo): g = np.unique(np.concatenate([ALL[todo][:, s] @ W for s in gens])); todo = g[kind[g] < 0]; kind[todo] = k
        k += 1
words = -(-len(P) // 64); pad = np.zeros((1 << N, words * 64), np.uint8); pad[:, :len(P)] = B
out = pathlib.Path(sys.argv[2]); np.concatenate([kind[:, None].astype(">i8"), np.packbits(pad, 1).reshape(1 << N, words, 8).copy().view(">i8")[:, :, 0]], 1).astype(">i8").tofile(out); print("n", n, "views", len(P), "builds", k, "words", words)
