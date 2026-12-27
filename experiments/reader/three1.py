"""THREE1: can the inner state tell TRUE links (same rule at the same kind of place), HALF links (same kind of place, another rule) and FOREIGN ones apart, when both texts say the rule?
/usr/bin/python3 three1.py states      python3 -B three1.py score      python3 -B three1.py power
Questions asked of the shelf: A 38 near notes (another trade, rule told, one other rule changed), B 38 stories with the rule filled in.  Shelf: the 38 far notes (other fields).  Texts of HOLE1, nothing new."""
import json, os, sys, numpy as np; H = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [H] + [os.path.join(H, "..", d) for d in ("shelf3", "hole", "inner", "known")]
R = os.path.join(H, "..", "..", "results", "HOLE1", ""); OUT = os.environ.get("THREE1", "/private/tmp/claude-501/s/723110316957/scratchpad/shelf3/three1.npy"); STEPS = (0, 8, 15, 29); T11 = 2.201
S = json.load(open(R + "stories.json")); N = json.load(open(R + "notes.json")); F = json.load(open(R + "far.json")); key = lambda x: (x["kind"], x["version"]); ks = [key(f) for f in F]
told = lambda k, v: f"{S[k]['story']} {S[k]['rules'][v]} {S[k]['later']}"
near = {key(x): x["text"] for x in N}; Q = {"A near notes": [near[k] for k in ks], "B told stories": [told(*k) for k in ks]}; FAR = [f["text"] for f in F]; kind = np.array([k for k, _ in ks]); same = kind[:, None] == kind[None]; true = np.eye(len(ks), dtype=bool); half = same & ~true
def states():
    import inner2 as I; from nb import load; m, t, c = load(); T = sum(Q.values(), []) + FAR; ids = [[c["bos_token_id"]] + t.encode(s, add_special_tokens=False).ids for s in T]; A = np.zeros((len(T), len(STEPS), c["hidden_size"]), np.float32)
    o = sorted(range(len(T)), key=lambda i: len(ids[i]))
    for g in (o[i:i + 6] for i in range(0, len(o), 6)): A[g] = I.batch(m, [ids[j] for j in g], STEPS)
    assert np.isfinite(A).all() and (np.abs(A).sum((1, 2)) > 0).all(); np.save(OUT, A); print(A.shape, "tokens", sum(map(len, ids)))
def share(M, good, bad, hard=None):
    """per kind: how often a good note stands before a bad one of the same question (ties half)"""
    r = {k: [] for k in dict.fromkeys(kind)}
    for i in range(len(M)):
        b = bad[i] if hard is None else bad[i] & hard[i]
        if b.any(): d = M[i][good[i]][:, None] - M[i][b][None]; r[kind[i]].append(((d > 0) + .5*(d == 0)).mean())
    return np.array([np.mean(v) if v else np.nan for v in r.values()])
def ci(v): v = v[~np.isnan(v)]; return v.mean(), v.mean() - T11*v.std(ddof=1)/len(v)**.5, v.mean() + T11*v.std(ddof=1)/len(v)**.5
def norm(a): return a/np.linalg.norm(a, axis=1, keepdims=True)
dc = lambda m: m - m.mean(0) - m.mean(1, keepdims=True) + m.mean()
def by_kind(a): return np.stack([x - a[kind == k].mean(0) for x, k in zip(a, kind)])
def sims(q, f, alt):
    """alt: with the alternatives on the table: what sisters have in common is taken out on both sides"""
    if alt: return norm(by_kind(q)) @ norm(by_kind(f)).T
    sd = np.concatenate([q - q.mean(0), f - f.mean(0)]).std(0) + 1e-6; return dc(norm((q - q.mean(0))/sd) @ norm((f - f.mean(0))/sd).T)
def label(M, W):
    a = ci(share(M, true, half)); d = ci(share(M, true, half) - share(W, true, half)); t, h = ci(share(M, true, ~same)), ci(share(M, half, ~same))
    if a[0] >= .65 and a[1] > .5: return "TELLS TRUE FROM HALF" if d[1] > 0 else "TELLS TRUE FROM HALF, NOT SHOWN BEYOND WORDS"
    return "KIND ONLY" if a[1] <= .5 and t[1] > .5 and h[1] > .5 else "NOT SETTLED"
def score():
    from match1 import stems; from sklearn.feature_extraction.text import TfidfVectorizer
    A = np.load(OUT).astype(float); n = len(ks); f3 = lambda c: "%.3f [%.3f, %.3f]" % c
    for z, (name, q) in enumerate(Q.items()):
        V = TfidfVectorizer(analyzer=stems, sublinear_tf=True).fit(q + FAR); tq, tf = V.transform(q).toarray(), V.transform(FAR).toarray(); w0 = tq @ tf.T
        for alt in (False, True):
            W = sims(tq, tf, alt) if alt else dc(w0); print(f"\n{name}, {'alternatives on the table (what sisters share is taken out)' if alt else 'each text by itself'}")
            for s, M in [("shared words", W)] + [(f"step {s}", sims(A[z*n:(z + 1)*n, i], A[2*n:, i], alt)) for i, s in enumerate(STEPS)]:
                x = f"   {s:12s} true before half {f3(ci(share(M, true, half)))}"
                if not alt: hard = w0 > w0[true][:, None]; x += f" | true before foreign {f3(ci(share(M, true, ~same)))} | half before foreign {f3(ci(share(M, half, ~same)))} | true before foreign ones that share more words {f3(ci(share(M, true, ~same, hard)))}; among the first six: true {np.mean([(M[i] >= np.sort(M[i])[-6])[i] for i in range(n)]):.2f}, half {np.mean([((M[i] >= np.sort(M[i])[-6]) & half[i]).sum() for i in range(n)]):.2f}"
                print(x)
                if s == "step 29":
                    print("      less shared words:", f3(ci(share(M, true, half) - share(W, true, half))), "| by kinds", [round(float(v), 2) for v in share(M, true, half)])
                    if alt: a = ci(share(M, true, half)); d = ci(share(M, true, half) - share(W, true, half)); print("   -> LABEL:", ("TELLS TRUE FROM HALF" if d[1] > 0 else "TELLS TRUE FROM HALF, NOT SHOWN BEYOND WORDS") if a[0] >= .65 and a[1] > .5 else "NOT SHOWN")
                    else: print("   -> LABEL:", label(M, W))
def power():
    r = np.random.default_rng(1)
    for e in (0, .5, 1, 1.5, 2):
        c = {}
        for _ in range(300): M = r.normal(size=(38, 38)) + 1.3*same + e*true; W = r.normal(size=(38, 38)) + .4*same; l = label(M, W); c[l] = c.get(l, 0) + 1
        print(f"true links {e} spreads above half ones: ", {k: round(v/300, 2) for k, v in sorted(c.items())}, "| true before half", round(float(np.mean([ci(share(r.normal(size=(38, 38)) + 1.3*same + e*true, true, half))[0] for _ in range(50)])), 2))
{"states": states, "score": score, "power": power}[sys.argv[1]]()
