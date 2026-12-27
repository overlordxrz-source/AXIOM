"""Does the inner step of the local model bring told notes of the same kind to the front for a HOLED story?  /usr/bin/python3 finder.py states [far] | python3 finder.py rank [far]
Step 29 is the one fixed in SHELF1; the texts are the holed stories (without the observed number) and the 38 notes"""
import json, os, sys, random; H = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [H] + [os.path.join(H, "..", d) for d in ("inner", "known")]; import hole1 as h; import numpy as np
SHELF = sys.argv[2] if len(sys.argv) > 2 else "notes"
def texts(): K = list(h.F); N = json.load(open(h.R + SHELF + ".json")); return K, N, [h.holed(k) for k in K] + [x["text"] for x in N]
def states():
    import inner2 as I; from nb import load; import mlx.core as mx; K, N, T = texts(); m, t, c = load(); ids = [[c["bos_token_id"]] + t.encode(s, add_special_tokens=False).ids for s in T]; A = np.zeros((len(T), len(I.KEEP), c["hidden_size"]), np.float32); o = sorted(range(len(T)), key=lambda i: len(ids[i])); mx.set_cache_limit(10 ** 9)
    for i in range(0, len(o), 4): mx.clear_cache(); g = o[i:i+4]; A[g] = I.batch(m, [ids[j] for j in g], I.KEEP)
    assert np.isfinite(A).all(); np.save(h.S + SHELF + "_states.npy", A); print(A.shape, I.KEEP)
def orders():
    import inner2 as I; from match1 import stems; from sklearn.feature_extraction.text import TfidfVectorizer; K, N, T = texts(); A = np.load(h.S + SHELF + "_states.npy").astype(float); n = len(K)
    def f(a):                                   # stories and notes are centred apart: they are told in different ways
        z = np.concatenate([(b - b.mean(0))/(a.std(0) + 1e-6) for b in (a[:n], a[n:])]); z /= np.linalg.norm(z, axis=1, keepdims=True); return z[:n] @ z[n:].T
    V = TfidfVectorizer(analyzer=stems, sublinear_tf=True).fit_transform(T); return K, N, {"words": (V[:n] @ V[n:].T).toarray(), **{f"step {k}": f(A[:, i]) for i, k in enumerate(I.KEEP)}}
def rank():
    K, N, M = orders(); r = random.Random(1); out = {}
    print("blind: same kind in the first six", round(np.mean([6*len(h.V[k])/38 for k in K]), 2), "; most possible", round(np.mean([len(h.V[k]) for k in K]), 2))
    for q, m in M.items():
        o = {k: sorted(range(len(N)), key=lambda j: (-m[i][j], r.random())) for i, k in enumerate(K)}; s = [sum(N[j]["kind"] == k for j in o[k][:6]) for k in K]; first = np.mean([N[o[k][0]]["kind"] == k for k in K]); rk = [o[k].index(j) + 1 for k in K for j in range(len(N)) if N[j]["kind"] == k]
        print(f"{q:8s} same kind in the first six {np.mean(s):.2f} ({s}); first is of the same kind {first:.2f}; a given relative among the first six {np.mean([x <= 6 for x in rk]):.2f}"); out[q] = o
    json.dump({q: out[q] for q in ("step 29", "words")}, open(h.R + SHELF + "_orders.json", "w"))
if __name__ == "__main__": dict(states=states, rank=rank)[sys.argv[1]]()
