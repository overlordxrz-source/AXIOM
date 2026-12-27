"""READER1: can the local model, by reading story and note TOGETHER, tell which far note fits, better than its inner step does by comparing them apart?  And does a fitting note make the true rule less surprising to it (a sign that could teach a layer without anybody supplying pairs)?
/usr/bin/python3 reader1.py read     then   python3 -B reader1.py score [fake SEED EFFECT]
Material of HOLE1 and SHELF4: 12 stories with a hole, 38 far notes, 8 known passages of manuals, 40 passages by lot."""
import json, os, sys, time, numpy as np; H = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [H] + [os.path.join(H, "..", d) for d in ("shelf3", "hole", "inner", "known")]; import long as l, hole1 as h
OUT = l.x.S + "reader1.json"; LOT = 40; t11 = 2.201
HEAD, MID = "Description:\n", "\n\nA note from another field:\n"
ASK = "\n\nQuestion: One thing in the description is not known. Does the note tell what happens at a place of the same kind, only with other things? Answer yes or no.\nAnswer:"
RULE = "\n\nWhat happens at the unknown place in the description:\n"
def material():
    K, N, Z, kind, T = l.texts(); n = len(K); m = len(N) + len(Z); return K, N, Z, T[:n], T[n:n + m + LOT], [x["kind"] for x in N], [x["version"] for x in N]
class Shared:
    """keys and values of a story, read once, set before every row of a batch"""
    def __init__(self, k, v): self.k, self.v, self.offset = k, v, k.shape[2]
    def update_and_fetch(self, k, v): import mlx.core as mx; b = k.shape[0]; return mx.concatenate([mx.broadcast_to(self.k, (b,) + self.k.shape[1:]), k], 2), mx.concatenate([mx.broadcast_to(self.v, (b,) + self.v.shape[1:]), v], 2)
class Keep:
    def __init__(self): self.offset = 0
    def update_and_fetch(self, k, v): self.k, self.v = k, v; return k, v
def run(m, x, caches, before):
    """x [rows, length]; caches one for each of the 44 steps; logits"""
    import mlx.core as mx; L = x.shape[1]; h = m.model.embed_tokens(x); i = mx.arange(L); mask = mx.concatenate([mx.zeros((L, before)), mx.where(i[:, None] < i[None], -1e9, 0.)], 1).astype(h.dtype); j = 0
    for _ in range(2):
        for f in m.model.layers: h = f(h, mask, caches[j]); j += 1
        h = m.model.norm(h)
    return h
def read():
    import mlx.core as mx, mlx.nn as nn; from nb import load; K, N, Z, S, C, kind, version = material(); R = h.st(); l.room(); m, tk, c = load(); mx.set_cache_limit(10**9); e = lambda s: tk.encode(s, add_special_tokens=False).ids; yes, no = e(" yes")[0], e(" no")[0]; Yes, No = e(" Yes")[0], e(" No")[0]; print("tokens for yes and no", yes, no, Yes, No, flush=True)
    done = json.load(open(OUT)) if os.path.exists(OUT) else {}; a = time.time(); w = 0; count = 0
    for i, k in enumerate(K):
        if k in done: continue
        p = [c["bos_token_id"]] + e(HEAD + S[i] + MID); keep = [Keep() for _ in range(44)]; q = run(m, mx.array([p]), keep, 0); last = mx.log(mx.softmax(m.lm_head(q[:, -1]).astype(mx.float32), -1)); mx.eval(last, [z.k for z in keep], [z.v for z in keep]); sh = [Shared(z.k, z.v) for z in keep]; rows = []
        for j, s in enumerate(C):
            b = e(s)[:320]; rows.append((j, "ask", b, e(ASK)))
            if j < len(N): rows += [(j, v, b, e(RULE + R[k]["rules"][v])) for v in h.V[k]]
        rows.sort(key=lambda r: len(r[2]) + len(r[3])); res = []; g = []; skip = len(e(RULE))
        def flush():
            nonlocal w, count
            if l.others() >= 2: b0 = time.time(); l.room(); w += time.time() - b0
            L = max(len(r[2]) + len(r[3]) for r in g); x = mx.array([r[2] + r[3] + [0]*(L - len(r[2]) - len(r[3])) for r in g]); lp = nn.log_softmax(m.lm_head(run(m, x, sh, len(p))).astype(mx.float32), -1); tok = mx.take_along_axis(lp[:, :-1], x[:, 1:, None], 2)[..., 0]; end = [len(r[2]) + len(r[3]) - 1 for r in g]; ans = mx.stack([lp[u, v] [mx.array([yes, Yes, no, No])] for u, v in enumerate(end)]); first = last[0][x[:, 0]]; mx.eval(tok, ans, first); tok, ans, first = np.array(tok), np.array(ans), np.array(first); count += x.size
            for u, r in enumerate(g):
                nb = len(r[2]); o = dict(c=r[0], what=r[1], n=nb, text=float(first[u] + tok[u, :nb - 1].sum()))
                if r[1] == "ask": o["yes"] = float(np.logaddexp(ans[u, 0], ans[u, 1]) - np.logaddexp(ans[u, 2], ans[u, 3]))
                else: o["rule"] = float(tok[u, nb - 1 + skip: nb + len(r[3]) - 1].sum()); o["m"] = len(r[3]) - skip
                res.append(o)
        for r in rows:
            if g and (len(g) + 1)*(len(r[2]) + len(r[3])) > 1500: flush(); g.clear()
            g.append(r)
        flush(); assert all(np.isfinite([v for v in o.values() if isinstance(v, float)]).all() for o in res); done[k] = res; json.dump(done, open(OUT, "w")); mx.clear_cache(); print(k, len(res), "rows", count, "tokens", round(time.time() - a), "s, waited", round(w), flush=True)
    print("all read")
def score(fake=None, effect="0"):
    from match1 import stems; from sklearn.feature_extraction.text import TfidfVectorizer
    K, N, Z, S, C, kind, version = material(); n, P = len(K), len(N); kind = np.array(kind, object); same = kind[None] == np.array(K, object)[:, None]; R = h.st(); rules = [(i, v, next(j for j in range(P) if kind[j] == k and version[j] == v)) for i, k in enumerate(K) for v in h.V[k]]; A = np.load(l.F, mmap_mode="r")[:, 3].astype(float); sd = A[n:].std(0) + 1e-6; q = (A[:n] - A[:n].mean(0))/sd; s = (A[n:n + len(C)] - A[n:].mean(0))/sd; M = {"apart: step 29": (q/np.linalg.norm(q, axis=1, keepdims=True)) @ (s/np.linalg.norm(s, axis=1, keepdims=True)).T}
    V = TfidfVectorizer(analyzer=stems, sublinear_tf=True).fit([*S, *C, *(R[K[i]]["rules"][v] for i, v, _ in rules)]); tr = V.transform; M["shared words"] = (tr(S) @ tr(C).T).toarray(); W3 = (tr([R[K[i]]["rules"][v] for i, v, _ in rules]) @ tr(C[:P]).T).toarray()
    if fake is None: D = json.load(open(OUT)); get = lambda k, w, f: np.array([o[f] for o in sorted((o for o in D[k] if o["what"] == w), key=lambda o: o["c"])]); L = np.array([[o["n"] for o in sorted((o for o in D[k] if o["what"] == "ask"), key=lambda o: o["c"])] for k in K]); M["together: note less surprising"] = np.array([get(k, "ask", "text") for k in K])/L; M["together: says yes"] = np.array([get(k, "ask", "yes") for k in K]); T3 = np.array([get(K[i], v, "rule") for i, v, _ in rules])
    else: r = np.random.default_rng(int(fake)); z = float(effect); E = np.concatenate([same, np.zeros((n, len(C) - P))], 1); M["together: note less surprising"] = r.normal(size=(n, len(C))) + z*E; M["together: says yes"] = r.normal(size=(n, len(C))) + z*E; T3 = r.normal(size=(len(rules), P)); T3[range(len(rules)), [j for *_, j in rules]] += z
    dc = lambda m: m - m.mean(0) - m.mean(1, keepdims=True) + m.mean(); st = lambda m: (lambda y: y/y.std())(dc(m[:, :P])); B = {k: st(m) for k, m in M.items()}; B["reading: both signs"] = st(B["together: note less surprising"] + B["together: says yes"]); B["apart and reading"] = st(B["apart: step 29"] + B["reading: both signs"])
    auc = lambda m: np.array([((m[i, same[i]][:, None] > m[i, ~same[i]][None]) + .5*(m[i, same[i]][:, None] == m[i, ~same[i]][None])).mean() for i in range(n)]); top = lambda m: np.array([np.mean([(m[i] > m[i, j]).sum() < 6 for i, v, j in rules if i == a]) for a in range(n)]); ci = lambda d: "%+.3f [%+.3f, %+.3f]" % (d.mean(), d.mean() - t11*d.std(ddof=1)/n**.5, d.mean() + t11*d.std(ddof=1)/n**.5)
    print("38 far notes, 12 stories, both means taken out.  How often a note of the story's own kind stands before one of another kind (blind .5) | the right note among the first six (blind .16), mean of kinds")
    for k, m in B.items(): print(f"   {k:32s} {auc(m).mean():.3f} | {top(m).mean():.3f}   by kinds {[round(float(x), 2) for x in auc(m)]}")
    d1 = auc(B["apart and reading"]) - auc(B["apart: step 29"]); d2 = auc(B["reading: both signs"]) - .5; lo = lambda d: d.mean() - t11*d.std(ddof=1)/n**.5; up = lambda d: d.mean() + t11*d.std(ddof=1)/n**.5; print("1. reading added to the inner step, gain", ci(d1), "| reading alone above blind", ci(d2), "->", "READING HELPS" if d1.mean() >= .05 and lo(d1) > 0 else "READING SEES THE KIND BUT ADDS NOTHING SHOWN" if lo(d2) > 0 else "READING BLIND" if up(d2) < .15 else "NOT SETTLED")
    c3 = lambda m: m - m.mean(1, keepdims=True); g3 = lambda m: np.array([np.mean([((m[a, np.arange(P) != j] < m[a, j]) + .5*(m[a, np.arange(P) != j] == m[a, j])).mean() for a, (i, v, j) in enumerate(rules) if i == b]) for b in range(n)]); sis = lambda m: np.array([np.mean([(m[a, j] > m[a, [x for x in range(P) if kind[x] == K[i] and x != j]]).mean() for a, (i, v, j) in enumerate(rules) if i == b and (kind == K[i]).sum() > 1]) for b in range(n)])
    T = {"note makes the true rule less surprising": T3 - np.array([T3[[a for a, r in enumerate(rules) if r[0] == i]].mean(0) for i, *_ in rules]) if fake is None else T3, "the same, sister rules not taken off": T3, "shared words of rule and note": W3}
    print("2. the rule is shown: how often its own note stands before the 37 others (blind .5) | before its sister notes of the same story (blind .5)"); [print(f"   {k:42s} {g3(c3(m)).mean():.3f} | {np.nanmean(sis(c3(m))):.3f}   by kinds {[round(float(x), 2) for x in g3(c3(m))]}") for k, m in T.items()]
    k0, k1, k2 = T; a, b = g3(c3(T[k1])), g3(c3(T[k2])); s1 = sis(c3(T[k0])); print("   against blind", ci(a - .5), "| against shared words", ci(a - b), "| among sisters against blind", ci(s1 - .5), "->", "CAN TEACH" if a.mean() >= .75 and lo(a - .5) > 0 and lo(s1 - .5) > 0 and lo(a - b) > 0 else "FEELS IT, NOT SHOWN BEYOND WORDS OR BEYOND THE KIND" if a.mean() >= .65 and lo(a - .5) > 0 else "NOT SHOWN")
    if fake is None:
        X = {k: dc(m) for k, m in M.items()}; print("3. beside: the 8 known passages of the manuals, share of the 40 passages by lot that stand behind them (blind .5), both means taken out"); lot = range(P + len(Z), len(C)); [print(f"   {k:32s}", [(z[0], round(float((m[K.index(z[0]), lot] < m[K.index(z[0]), P + e]).mean()), 2)) for e, z in enumerate(Z)], "mean", round(float(np.mean([(m[K.index(z[0]), lot] < m[K.index(z[0]), P + e]).mean() for e, z in enumerate(Z)])), 2)) for k, m in X.items()]
if __name__ == "__main__": dict(read=read, score=score)[sys.argv[1]](*[a for a in sys.argv[2:] if a != "fake"])
